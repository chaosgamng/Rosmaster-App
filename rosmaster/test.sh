#! /bin/bash

###############################################################################
# This is used to start the python programs they do not work unless you do this
# (I think) 
# all you need to do is change the ~/Rosmaster-App/rosmaster/FILENAME.py to the file you want or to a different python file but keep everything else the same
###############################################################################


sleep 8

gnome-terminal -- bash -c "python3 ~/Rosmaster-App/rosmaster/t.py;exec bash"

wait
exit 0

