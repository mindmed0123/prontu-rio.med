#!/bin/sh
# Uso: sh kit/reel/add-musica.sh <video-sem-som.mp4> <musica.mp3> <saida.mp4> [inicio_em_segundos, padrão 10]
# Corta a música no tamanho do vídeo a partir do início indicado (pula a introdução), com fade de entrada e saída.
INI=${4:-10}
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1")
ffmpeg -y -loglevel error -i "$1" -ss "$INI" -i "$2" -filter_complex "[1:a]atrim=0:$D,asetpts=N/SR/TB,volume=0.6,afade=t=in:st=0:d=0.4,afade=t=out:st=$(echo "$D - 1.5" | bc):d=1.5[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart "$3"
