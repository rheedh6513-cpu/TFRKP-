#!/bin/bash
set -euo pipefail
base=../preview/HongNak_Election_Portraits
if [ ! -f work/ride.rgba ] || [ "$(wc -c <work/ride.rgba)" -ne 2319360000 ]; then bash render.sh; fi
node result.cjs | ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgba -s 1600x800 -r 30 -i - -vf "format=yuv420p" -c:v libx264 -threads 5 -preset veryfast -crf 15 -movflags +faststart "${base}.mp4"
node result.cjs preview
montage ../preview/{wide0,0,wide1,1,wide2,2}.png -tile 2x3 -geometry 850x425+2+2 -background '#091832' "${base}.png"
ffmpeg -loglevel error -y -i "${base}.mp4" -filter_complex "[0:v]fps=15,scale=640:320:flags=lanczos,split[al][ar];[al]palettegen=stats_mode=diff[p];[ar][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle" -loop 0 "${base}.gif"
for f in ${base}.{gif,mp4};do ffprobe -v error -show_entries stream=duration,width,height,nb_frames "$f";done
ls -lh ${base}.*
