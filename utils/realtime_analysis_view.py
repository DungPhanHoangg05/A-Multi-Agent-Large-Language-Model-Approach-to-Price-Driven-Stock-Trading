"""Chiếu một phân tích realtime hoàn tất sang bố cục Original, giữ decision/policy và nguồn BICL."""
from __future__ import annotations

import ast
from copy import deepcopy
from functools import lru_cache
from inspect import getsource
from pathlib import Path
import re
from typing import Any

from markupsafe import escape

from core.finalize_serving_profile import VERSION as FINALIZED
from core.serving_registry import LABELS, MAIN_IDS
from core.serving_live.catalog import CATALOG

METHODS = {
    'bayesian_v1': ('Xem các giao dịch đã kết thúc của cùng mã trong trạng thái thị trường tương tự. Tác nhân quyết định có thể xem tỷ lệ lãi sau phí và tối đa ba ví dụ gần với tín hiệu hôm nay.',
                    'Looks at completed trades for the same stock in similar market conditions. The decision agent can see the historical rate of profit after costs and up to three examples similar to today’s signals.'),
    'C2': ('Tìm các giao dịch cũ có cả bốn tín hiệu giống hiện tại: xu hướng, mẫu biểu đồ, Alpha và chỉ báo. Hệ thống chỉ gửi thống kê hoặc ví dụ đạt ngưỡng kiểm tra.',
           'Looks for past trades matching all four current signals: trend, chart pattern, alpha and indicators. It sends only statistics or examples that pass its checks.'),
    'A_tp_pool': ('Để có thêm trường hợp cho phần thống kê, hệ thống chỉ yêu cầu khớp xu hướng và mẫu biểu đồ. Các ví dụ cụ thể vẫn phải qua bộ lọc riêng.',
                  'To give the statistics more cases to draw on, this version matches only trend and chart pattern. Individual examples still go through a separate filter.'),
    'B_semantic': ('Dùng cùng cách chọn và tính như C2. Tác nhân quyết định nhận cách diễn đạt rõ hơn về số trường hợp, tỷ lệ và độ bất định.',
                   'Uses the same selection and calculations as C2. It gives the decision agent a clearer description of the counts, rates and uncertainty.'),
    'MT_BICL': ('Trước hết, hệ thống kiểm tra các dữ kiện như giá so với SMA20 và MACD so với đường tín hiệu để lập quyết định tham chiếu. Sau đó, hệ thống dùng các nhóm giao dịch cũ để ước tính lợi ích sau phí của việc đổi quyết định.',
                'First, the system checks facts such as price versus its 20-session average and MACD versus its signal line to establish a reference decision. It then uses groups of past trades to estimate whether a change could pay off after costs.'),
}

# Ví dụ đối chiếu từ predictions.csv của lần đầu và predictions.json của lần bổ sung.
HISTORICAL_CASES = {
    'bayesian_v1': ('FPT', '2026-09-23', 'earlier', 3, -4.16),
    'C2': ('VNM', '2025-10-01', 'followup', 0, -0.86),
    'A_tp_pool': ('VNM', '2025-10-01', 'followup', 0, -0.86),
    'B_semantic': ('VNM', '2025-10-01', 'followup', 0, -0.86),
    'MT_BICL': ('MBB', '2026-07-01', 'earlier', 3, -2.62),
}


@lru_cache(maxsize=None)
def _factor_implementation(alpha_id: str) -> str:
    """Hiển thị biểu thức của handler với cùng cửa sổ cố định như bộ tính causal."""
    from core.alpha_compare import ALPHA_REGISTRY
    from core.causal_alpha import WINDOW_REPLACEMENTS

    entry = ALPHA_REGISTRY.get(alpha_id)
    if entry is None:
        return ''

    class FixedWindows(ast.NodeTransformer):
        def visit_Call(self, node: ast.Call) -> ast.AST:
            window = WINDOW_REPLACEMENTS.get(ast.unparse(node))
            return ast.Constant(window) if window is not None else self.generic_visit(node)

    function = FixedWindows().visit(ast.parse(getsource(entry[0]))).body[0]
    if ast.get_docstring(function) is not None:
        function.body = function.body[1:]
    return ast.unparse(function)


def research_factor_metadata(alpha_id: str, language: str) -> dict:
    """Ghép mô tả song ngữ với cùng biểu thức triển khai dùng cho cả hai bản."""
    from core.alpha_compare import get_alpha_template
    metadata = {**get_alpha_template(alpha_id, language), 'implementation':_factor_implementation(alpha_id)}
    if alpha_id == 'CURRENT_1_FDM':
        return {**metadata, 'formula':'tanh(0.5 × ROC_adj × V / ADV20)',
                'interp':('Động lượng điều chỉnh theo biến động, có trọng số theo khối lượng.' if language == 'vi' else
                          'Volatility-adjusted momentum weighted by volume.')}
    if alpha_id == 'CURRENT_2_SFA':
        return {**metadata, 'type':'OHLCV', 'formula':'tanh(1.5 × tanh(MACD_hist / (0.005 × C + 10⁻⁹)) + 0.5 × ROC_adj)',
                'interp':('Kết hợp histogram MACD với động lượng giá điều chỉnh theo biến động.' if language == 'vi' else
                          'Combines the MACD histogram with volatility-adjusted price momentum.')}
    return metadata


def selector_statistics(symbol: str, cutoff: str, snapshot_id: str | None, selector_hash: str | None) -> dict[str, Any]:
    """Chỉ hiện thống kê fit nếu selector nguồn khớp đúng hash của kết quả live."""
    from core.finalize_bank_resources import ASSETS
    from core.unified_contracts import digest
    from core.unified_protocol import read

    if not snapshot_id or not selector_hash:
        return {}
    try:
        artifact = read(Path(__file__).resolve().parents[1], ASSETS + 'selectors.json')[symbol]
        payload = artifact['payload']
        parent = digest(payload)
        transferred = digest({'version': FINALIZED + '/live_selector_transfer_v1', 'parent': parent,
                              'capture': snapshot_id, 'cutoff': cutoff})
        if parent != artifact['sha256'] or transferred != selector_hash:
            return {}
        ranking = next(row['ranking'] for row in payload['validation_search'] if row['threshold'] == payload['threshold'])
        returns = {row['alpha_id']: row['mean_strategy_return'] for row in ranking}
        factors = {item['alpha_id']: {'train_ic':payload['candidates'][item['alpha_id']]['train_ic'],
                                       'validation_return_pct':100 * returns[item['alpha_id']]}
                   for item in payload['selected']}
        return {'threshold':payload['threshold'], 'factors':factors}
    except (OSError, ValueError, KeyError, TypeError, StopIteration):
        return {}


def can_project(data: dict, *, variant: str | None = None) -> bool:
    """Chỉ mở báo cáo từ kết quả 1D hoàn tất có đúng một điểm và một repeat."""
    request = data['identity']['request']
    ids = data['requested_ids']
    timeframe = request.get('chart_timeframe')
    daily = timeframe == '1d' or (timeframe is None and request.get('version') == FINALIZED and request.get('timeframe') == '1d')
    if data['state'] != 'completed' or not daily or request['repeats'] != 1 or len(data['snapshots']) != 1:
        return False
    live = request.get('data_source') == 'live'
    if variant is None:
        return live and request['mode'] == 'analyze' and len(ids) == 1 and ids[0] in MAIN_IDS
    return (request['version'] == FINALIZED and request['mode'] == ('compare' if live else 'backtest')
            and len(request['symbols']) == 1 and request['start_date'] == request['end_date']
            and len(ids) == 2 and ids[0] != ids[1] and all(item in MAIN_IDS for item in ids) and variant in ids)


def _saved_prior_statistics(trace: dict, evidence: dict, sent: bool) -> dict | None:
    """Đọc P/C/B và gate đã lưu của prior OHLCV, giữ nguyên cả mẫu số bằng không."""
    archived = evidence.get('statistics') or evidence.get('stats') or {}
    conditional = trace.get('conditional')
    counts = trace.get('counts') or archived.get('metrics')
    if not counts:
        return None
    if archived.get('conditional_count') is not None:
        conditional = archived
    gate = trace.get('gate') or evidence.get('gate') or {}
    ready = gate.get('ready_metric_ids', ())
    metrics = (conditional or {}).get('metrics', {})
    rows = []
    for key, population in counts.items():
        raw_population = population.get('raw_counts', {}).get('population')
        row = {'id':key, 'population':(f"{raw_population['success_count']}/{raw_population['support_count']}"
                                       if raw_population else f"{population['numerator']}/{population['denominator']}"),
               'rate':population.get('rate'), 'in_prompt':sent and (conditional is None or key in ready)}
        if key in metrics:
            metric = metrics[key]
            raw = metric['raw_counts']
            row.update({group:f"{raw[group]['success_count']}/{raw[group]['support_count']}"
                        for group in ('conditional','background')})
            row.update(posterior=metric['posterior_mean'], interval=metric['credible_interval'])
        rows.append(row)
    groups = (conditional or {}).get('groups') or {}
    return {'conditional':conditional is not None,
            'population_count':len(trace['population_ids']) if 'population_ids' in trace else archived.get('population_count'),
            'conditional_count':archived.get('conditional_count', len(groups['conditional']) if 'conditional' in groups else None),
            'background_count':archived.get('background_count', len(groups['background']) if 'background' in groups else None),
            'rows':rows,
            'example_reasons':gate.get('examples_reason_codes', [])}


def _historical_examples(trace: dict, evidence: dict, projection: dict) -> list[dict]:
    """Chỉ hiển thị mã cổ phiếu, ngày và lợi nhuận có trong bằng chứng đã lưu."""
    if 'selected_ids' in trace:
        prefix = (trace.get('request') or {}).get('prefix') or ''
        returns = dict(re.findall(r'^([^\s]+) T/P/A/I=[+0-]+ [WL] ([+-]?[\d.eE+-]+%)$', prefix, re.M))
        records = [{'episode_id':key, 'prompt_return':returns.get(key)} for key in trace['selected_ids']]
    else:
        records = projection.get('exemplars') or evidence.get('tasks') or []
    examples = []
    for record in records:
        identifier = re.fullmatch(r'([A-Z0-9]+)[:-](\d{4}-\d{2}-\d{2})', record.get('episode_id') or '')
        symbol, day = identifier.groups() if identifier else (None, None)
        value = (record.get('outcome') or {}).get('net_return_pct')
        if 'r_net_fraction' in record:
            value = 100 * record['r_net_fraction']
        examples.append({'symbol':record.get('symbol') or symbol, 'date':record.get('as_of_date') or day,
                         'exit_date':record.get('exit_date'),
                         'net_return':f'{value:+.2f}%' if value is not None else record.get('prompt_return')})
    return examples


def _bicl_coverage(trace: dict, stats: dict | None, examples: list[dict], sent: bool,
                   branch: dict, wire: dict, *, multitask: bool) -> dict:
    """Phân biệt các mẫu đã xét với bằng chứng thực tế được dùng ở bước quyết định."""
    if multitask:
        utility = branch.get('utility') or {}
        projection = branch.get('projection') or {}
        return {'mode': 'reviewed' if sent and branch.get('eligible') is True else 'unverified',
                'group_count': len(projection['summary']) if 'summary' in projection else None,
                'gains': utility.get('gain_count'), 'losses': utility.get('loss_count'),
                'delta': wire.get('q10_delta_U_net_fraction')}
    metrics = sum(metric['in_prompt'] and (metric.get('posterior') is not None or metric['rate'] is not None)
                  for metric in (stats or {}).get('rows', ()))
    selected = len(examples) if sent else 0
    mode = ('both' if metrics and selected else 'statistics' if metrics else
            'examples' if selected else 'recorded' if sent else 'unverified')
    return {'mode': mode, 'closed_count': trace.get('eligible_count'),
            'metrics_sent': metrics, 'examples_sent': selected}


def project(data: dict, language: str, *, articles: list[dict] | None = None, variant: str | None = None) -> dict:
    """Chiếu báo cáo đã lưu, không gọi model hoặc tính lại policy."""
    if not can_project(data, variant=variant):
        raise ValueError('Bố cục phân tích chỉ nhận một kết quả 1D hoàn tất của phương pháp đã chọn')
    request = data['identity']['request']
    finalized = request['version'] == FINALIZED
    if variant is None:
        variant = data['requested_ids'][0]
    row = next(row for row in data['rows'] if row['requested_id'] == variant and row['repeat'] == 0)
    point = row['point_id']
    payload = data['snapshots'][point]['payload']
    details = data['policy_details']
    detail = details[f'forecast/{point}/r0/{variant}']
    executed = details[f"forecast/{point}/r0/{row['executed_id']}"]
    reply = deepcopy(executed['raw_reply'] or {})
    verified_decision = detail.get('decision_display')
    if verified_decision:
        reply.update(verified_decision['vi'])
    # Policy có thể giữ anchor/common thay đề xuất raw; UI luôn hiện quyết định cuối đã durable.
    reply['decision'] = row['final_prediction']
    reply.setdefault('forecast_horizon','T+2.5')
    reports = {role:str(escape(payload.get(role+'_report') or '')) for role in ('indicator','pattern','trend','alpha')}
    from utils.analysis_sentiment_view import sentiment_view
    source_sentiment = payload.get('sentiment_data') or {}
    sentiment = (deepcopy(source_sentiment) if finalized else
                 sentiment_view(source_sentiment,articles,row['symbol'],row['as_of_date']))
    if finalized:
        sentiment['model_used'] = sentiment.get('scorer_version')
        scored = sentiment.get('scored_articles') or []
        main = sentiment.get('main_sentiment') or {}
        if main.get('avg_score') is not None:
            score = main['avg_score']
            main['label'] = 'positive' if score > .1 else 'negative' if score < -.1 else 'neutral'
            label_order = ('negative','positive','neutral')
            labels = []
            for article in scored:
                probabilities = article.get('probabilities')
                labels.append(label_order[probabilities.index(max(probabilities))] if probabilities else article.get('label'))
            sentiment['distribution_available'] = (len(labels) == main['article_count'] and
                                                   all(label in label_order for label in labels))
            if sentiment['distribution_available']:
                main.update(positive=labels.count('positive'),negative=labels.count('negative'),neutral_count=labels.count('neutral'))
    chart = data.get('realtime_chart') or payload.get('price_prefix') or {}
    candles = len(chart.get('Datetime',[]))
    result = {'success':True,'serving_analysis':True,'report_language':'vi','asset_name':row['symbol'],'timeframe':'1D',
        'data_length':min(45,candles) if finalized else candles, 'technical_indicators':reports['indicator'],
        'pattern_analysis':reports['pattern'],'trend_analysis':reports['trend'],'alpha_analysis':reports['alpha'],
        'pattern_chart':payload.get('pattern_image') or '', 'trend_chart':payload.get('trend_image') or '',
        'sentiment_data':sentiment,'sentiment_analysis':str(escape(payload.get('sentiment_report') or '')),
        'final_decision':reply,'analysis_version_id':variant,'analysis_version':LABELS[variant][int(language=='en')],
        'run_id':data['run_id'],'execution_profile':request['version'],'analysis_cutoff':row['as_of_date'],
        'analysis_captured_at':(data.get('live_input') or {}).get('captured_at'), 'final_action':row['final_action'],
        'research_profile':finalized,'scientific_status':data.get('scientific_status'),
        'catalog_live':(data.get('live_input') or {}).get('support_scope') == CATALOG}
    result['ui_report_pairs']=deepcopy(data.get('presentations',{}).get(point,{}))
    if verified_decision:
        result['verified_decision_explanation'] = True
        result['ui_report_pairs']['decision'] = deepcopy(verified_decision)
    elif executed.get('display_en'):
        result['ui_report_pairs']['decision']={'vi':reply,'en':deepcopy(executed['display_en'])}
    common = payload.get('causal_alpha',{}).get('projection') or {}
    if finalized:
        result['research_alpha_factors'] = deepcopy(common.get('factors') or [])
        result['research_alpha_selector'] = common.get('selector_sha256')
        result['research_alpha_statistics'] = selector_statistics(row['symbol'], row['as_of_date'],
            request.get('snapshot_id'), result['research_alpha_selector'])
        result['research_alpha_counts'] = {signal:sum(factor['signal'] == signal for factor in result['research_alpha_factors'])
                                           for signal in ('TĂNG','GIẢM','TRUNG TÍNH')}
        result['research_news_missing_reason'] = sentiment.get('missing_reason')
        result['research_news_count'] = sentiment.get('verified_article_count')
        result['live_news'] = deepcopy(sentiment.get('live_news'))
    elif variant != 'original_fix':
        result.update(common_alpha_analysis=str(escape(common.get('report') or '')),
            common_alpha_factors=deepcopy(common.get('factors') or []),common_alpha_cutoff=common.get('cutoff'),
            common_alpha_selector=common.get('selector_sha256'))
    if variant != 'original_fix':
        trace = detail['context'].get('trace') or {}
        aux = detail['context'].get('aux') or {}
        evidence = trace.get('evidence') or trace.get('retrieval') or {}
        prefix = (trace.get('request') or {}).get('prefix')
        used_reference = row['executed_id'] != variant
        sent = row['raw_prediction'] is not None and not used_reference
        prior_sent = sent and bool(prefix or trace.get('retrieval'))
        statistics = _saved_prior_statistics(trace, evidence, prior_sent)
        branch = aux.get('branch') or {}
        mt_projection = branch.get('projection') or {}
        policy = detail['policy']
        wire = policy.get('wire') or policy
        fallback = next((item for item in (trace.get('reason'), row.get('fallback_reason'), row.get('bypass_reason')) if item), None)
        multitask = variant == 'MT_BICL'
        reference = wire.get('anchor_action') if multitask else next(
            (item['final_action'] for item in data['rows'] if item['requested_id'] == 'original_common'
             and item['point_id'] == point and item['repeat'] == row['repeat']), None)
        examples = _historical_examples(trace, evidence, mt_projection)
        coverage = _bicl_coverage(trace, statistics, examples, sent if multitask else prior_sent,
                                  branch, wire, multitask=multitask)
        regime = evidence.get('current_regime') or evidence.get('metadata', {}).get('current_regime')
        if regime is None and prefix:
            match = re.search(r'\bR=(BULL|BEAR|CHOPPY|CONSOLIDATION)\b', prefix)
            regime = match[1] if match else None
        result['bicl'] = {'method':METHODS[variant][int(language=='en')],
            'reason':(policy.get('reason') or wire.get('reason') or fallback) if multitask else fallback,
            'used_reference':used_reference, 'coverage':coverage, 'case':HISTORICAL_CASES[variant],
            'raw':row['raw_prediction'],
            'action':row['final_action'],'cutoff':row['as_of_date'],'captured_at':result['analysis_captured_at'],
            'reference':reference,'examples':examples,'regime':regime,
            'statistics':statistics,
            'groups':[{key:group.get(key) for key in ('n','wins','mean_r_net_fraction')}
                       for group in mt_projection.get('summary', [])],
            'facts':{key:value for key,value in (aux.get('packet') or {}).get('numeric',{}).items()
                     if key in ('close','sma20','macd','signal')}}
    if result.get('bicl'):
        result['ui_bicl_views']={lang:{'method':description}
                                 for lang,description in zip(('vi','en'), METHODS[variant])}
    return result
