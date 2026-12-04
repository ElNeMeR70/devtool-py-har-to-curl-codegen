# devtool-py-har-to-curl-codegen — Browser HAR Network Capture to cURL & Python Request Converter

> Parses Chrome/Firefox DevTools .har files, strips noisy tracking cookies if requested, and generates clean reproducible cURL commands and Python urllib/httpx snippets.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-success.svg)](#)

## Overview | نظرة عامة
**EN:** Parses Chrome/Firefox DevTools .har files, strips noisy tracking cookies if requested, and generates clean reproducible cURL commands and Python urllib/httpx snippets.

**AR (محول تسجيلات الشبكة HAR إلى أوامر cURL وأكواد Python):** يحوّل ملفات الشبكة .har المستخرجة من المتصفح إلى أوامر cURL جاهزة للتنفيذ وأكواد بايثون نظيفة.

## Quick Start | التشغيل السريع
```bash
git clone https://github.com/ElNeMeR70/devtool-py-har-to-curl-codegen.git
cd devtool-py-har-to-curl-codegen
python core.py network_capture.har
```

## Run Unit Tests | تشغيل الاختبارات
```bash
python -m unittest discover -v
```

## Author
**Eng. Mahmoud Bek ElNemer** (`@ElNeMeR70`) — [ElNeMeR Mega Hub](https://elnemer-ai.com/megahub/tool.php?name=devtool-py-har-to-curl-codegen)
