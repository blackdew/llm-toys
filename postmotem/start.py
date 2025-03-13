#!/usr/bin/env python3
"""
Postmortem 시작 스크립트
이 스크립트는 `python -m postmotem.start` 명령으로 실행할 수 있는 간단한 진입점입니다.
"""

import streamlit.web.cli as stcli
import sys
import os
from postmotem.run import main

if __name__ == "__main__":
    main() 