#!/bin/sh
# Uso: sh kit/reel/add-musica.sh <video-sem-som.mp4> <musica.mp3> <saida.mp4>
# Corta a música no tamanho do vídeo, com fade de entrada (0,5 s) e saída (1,5 s), volume de fundo.
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1")
ffmpeg -y -loglevel error -i "$1" -i "$2" -filter_complex "[1:a]atrim=0:$D,asetpts=N/SR/TB,volume=0.55,afade=t=in:st=0:d=0.5,afade=t=out:st=$(echo "$D - 1.5" | bc):d=1.5[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart "$3"
