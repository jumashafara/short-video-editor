from sbkit import *
# still(panel, clip number, seconds in the raw clip); then one scene per panel.
still(1,1,2.0)
scene('0:00','Opening line',1,big('Big word.')+cap('one *key word','P'),'Why this moment works, in plain words.','Orange note: anything the person must decide.')
scene('check','TikTok check',1,big('Big word.'),'The orange areas are roughly what TikTok covers.','Guide only, not in the video.',zones=True)
make('Video name storyboard','Length, order and what changes, in two short sentences.')
