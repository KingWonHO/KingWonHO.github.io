---
layout: page
permalink: /ko/publications/
title: 논문
description: 학술지 논문, 학술대회 논문, 프리프린트를 최신순으로 정리했습니다.
nav: true
nav_order: 2
---

<script src="{{ '/assets/js/bibsearch.js' | relative_url | bust_file_cache }}" type="module"></script>
<input type="text" id="bibsearch" spellcheck="false" autocomplete="off" class="search bibsearch-form-input" placeholder="검색어를 입력하세요">

<div class="publications">

{% bibliography %}

</div>
