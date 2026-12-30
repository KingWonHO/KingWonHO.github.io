---
layout: page
permalink: /ko/publications/
title: 논문
description: 국외 논문과 국내 논문을 나누어 최신순으로 정리했습니다.
nav: true
nav_order: 2
---

<script src="{{ '/assets/js/bibsearch.js' | relative_url | bust_file_cache }}" type="module"></script>
<input type="text" id="bibsearch" spellcheck="false" autocomplete="off" class="search bibsearch-form-input" placeholder="검색어를 입력하세요">

{% include publication_groups.liquid %}
