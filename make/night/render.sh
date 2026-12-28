export LD_LIBRARY_PATH=/usr/local/lib; cd "$(dirname "$0")"; mkdir -p /tmp/night
CLOSE='[[19,-0.60,1],[21.5,-0.47,0],[25,0.36,1],[30,0.66,0]]' SY=.1667 YAW=-42 FOV=60 A=-.90 B=.85 AT=.007 python3 scene.py /tmp/night/fp 1080 1200 420 -exr > /tmp/night/fp.log 2>&1
CLOSE='[[34,-0.36,1],[37,-0.29,0],[45,0.30,1],[60,0.46,0]]' SY=.085 YAW=-34 FOV=40 A=-.74 B=.66 SP=90 SH=17 CO=.6 SKY=.8 AT=.008 python3 scene.py /tmp/night/fw 1920 900 320 -exr > /tmp/night/fw.log 2>&1
python3 pack.py /tmp/night/fp.exr p .25; TOP=.3 python3 pack.py /tmp/night/fw.exr w .22
