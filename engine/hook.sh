#!/bin/bash
# hook.sh slug top|bottom "line1" "line2"  -> episodes/slug/slug-v2.mp4 (hook text burned in)
s=$1; pos=$2; d=/home/claude/ai-vooma/episodes/$s
F=/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf
printf '%s' "$3" > /tmp/$s.l1; printf '%s' "$4" > /tmp/$s.l2
if [ "$pos" = top ]; then y1=250; y2=350; elif [ "$pos" = low ]; then y1=1660; y2=1760; else y1=1500; y2=1600; fi
ffmpeg -v error -y -i $d/$s-v1.mp4 -vf "drawtext=fontfile=$F:textfile=/tmp/$s.l1:fontsize=80:fontcolor=white:borderw=9:bordercolor=black:x=(w-tw)/2:y=$y1,drawtext=fontfile=$F:textfile=/tmp/$s.l2:fontsize=80:fontcolor=white:borderw=9:bordercolor=black:x=(w-tw)/2:y=$y2" -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -c:a copy -movflags +faststart $d/$s-v2.mp4 && echo "HOOK $s"
