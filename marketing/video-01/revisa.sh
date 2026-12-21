#!/bin/bash
# Un fotograma por segundo del vídeo final, y los datos del fichero.
cd "$(dirname "$0")"; V=${1:-../out/video-01.mp4}
ffprobe -v error -show_entries stream=codec_name,profile,width,height,r_frame_rate,pix_fmt,sample_rate,channels:format=duration,size -of default=nw=1 $V
ffmpeg -y -loglevel error -i $V -vf "fps=1:start_time=0,scale=360:-1,tile=10x3" -frames:v 1 tmp/revision.jpg
ffmpeg -hide_banner -i $V -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
