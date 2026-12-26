#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
ffmpeg -v error -y -i ../captions.srt public/captions.vtt
cp ../film.mp4 public/Kujo-Agents.mp4
ffmpeg -v error -y -ss 6 -i ../film.mp4 -frames:v 1 -q:v 2 public/poster.jpg
npx --yes wrangler@4.177.0 deploy
