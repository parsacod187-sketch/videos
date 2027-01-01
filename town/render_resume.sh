#!/bin/bash
# Rendert hoechstens 9 Minuten am Stueck und macht beim naechsten Aufruf weiter: bash town/render_resume.sh town/stories/<slug>.json
OUT=${OUT:-/home/claude/out} timeout 540 python3 "$(dirname "$0")/make.py" "$1" 2>&1 | grep -v HINWEIS | tail -4
