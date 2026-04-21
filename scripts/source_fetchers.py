#!/usr/bin/env python3
from typing import List, Dict


def collect_candidates(config: dict) -> List[Dict[str, str]]:
    sources = config.get('sources', [])
    items = []
    for idx, source in enumerate(sources, start=1):
        items.append({
            'title': source['name'],
            'source_name': source['name'],
            'source_url': source['url'],
            'canonical_url': source['url'],
            'rank_hint': idx,
        })
    return items
