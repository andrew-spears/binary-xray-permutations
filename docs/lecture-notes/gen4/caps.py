from frames import *
S=D['small']; B=D['big']
capS=dict(
u="A solution of <b>u</b>. Each stone is labelled by its target, which is its row + column. We need the targets of <b>w</b> instead: the <b>2</b> must become a <b>5</b>, the <b>16</b> must become a <b>13</b>, and the other six targets stay.",
lift="Lift stones 2, 6 and 7 at the low corner and 16 at the high corner (dashed). Their lines are now free: <span class=L>blue</span> for the low corner (rows 1, 3, 4 and columns 1, 2, 4), <span class=H>orange</span> for the high corner (row 8 and column 8). A small number at a crossing is the target a stone placed there would get. At the end we must put back 5, 6 and 7 on blue crossings and 13 on an orange one. Not possible yet: the only orange crossing is 16. The four stones still on the board (8, 10, 11, 12) are the <b>core</b>. They may move, but each keeps its target.",
m1opt="<b>Move 1.</b> The table says <b>k = 1</b>, so the mirror line is row − col = 1 (dashed). Free column 1 has partner row 1 + 1 = 2, which holds stone 8, so a chain starts there. It runs 8 → 10 and ends at free row 4 (<span class=R>red</span>). A second chain starts at free column 4 (partner row 5 holds stone 12) and ends at row 8, at the high corner (<span class=G>green</span>). Small numbers next to the stones give their order along each chain. The table says: flip red.",
m1done="After move 1. Two stones moved, but the free lines changed only at the chain's two ends. Free column 1 was replaced by row 2 (= 1 + k), and free row 4 by column 3 (= 4 − k). In the worst case, 3 more moves are needed.",
m2opt="<b>Move 2.</b> k = 2. Three chains. <span class=R>Red</span>: column 2 → stone 10 → row 8, from the low corner to the high one. <span class=G>Green</span>: column 3 → stone 12 → row 9, just above the board. <span class=P>Purple</span>: column 4 → 11 → 8 → row 3, low to low. The table says: flip red.",
m2done="Stone 10 jumped across the board into row 8. Now the low corner has four free rows (1–4) but only two free columns (3, 4), and the high corner has no free row at all. That can't be filled, because each stone we put back needs one row and one column.",
m2slide="Fix it with a <b>slide</b>: every stone moves one step down and one step right. That is a step along its own target line, so no target changes. Row 1 and column 8 are empty, so no stone leaves the board.",
m2slid="Balanced again. Low corner: rows 1, 2, 3 and columns 1, 4, 5. High corner: row 8 and column 7. At most 1 move to go.",
m3opt="<b>Move 3.</b> k = −3. Three chains, all starting at the high corner. <span class=R>Red</span>: column 7 → 12 → 11 → row 3. <span class=G>Green</span>: column 10 → stone 10 → row 0. <span class=P>Purple</span>: column 9 → stone 8 → row −1. Columns 9 and 10 are off the board. Lines off the board count as free (nothing is there), so chains can start or end there. Green and purple would carry a stone off the board. The table says: flip red.",
m3done="This chain ran from the high corner to the low one, so now the low corner has two free rows and four free columns.",
m3slide="So slide the other way: one step up and one step left.",
m3slid="Low corner: rows 1, 2, 3 and columns 3, 4, 5. High corner: row 5 and column 8. (On a board this small the corners overlap; the colour records which corner a line belongs to, not where it is.) The crossings now include 5, 6, 7 and 13.",
fill="Put back 5 at (2,3), 6 at (1,5), 7 at (3,4) and 13 at (5,8). The targets are now 5 6 7 8 10 11 12 13, so this is a solution of <b>w</b>.",
)
capB=dict(
u="A solution of <b>u</b> (targets 3 7 10 12 … 30 35). This one was picked at random. The proof never looks inside it, so any solution will do. We need <b>w</b>: the <b>3</b> must become a <b>6</b> and the <b>35</b> must become a <b>32</b>.",
lift="Lift 3, 7 and 10 at the low corner and 35 at the high corner. <span class=L>Blue</span> (low corner): rows 2, 4, 5 and columns 1, 2, 6. <span class=H>Orange</span> (high corner): row 17 and column 18. We must end with blue lines that can take targets 6, 7, 10 and orange lines that can take 32. The other 14 stones are the core. The table says this position is won in at most 8 moves.",
m1opt="<b>Move 1.</b> k = −1, so the mirror line is row − col = −1. Two chains. <span class=R>Red</span>: free column 2 has partner row 2 + k = 1, which holds stone 12. From there the chain wanders through 13 stones before ending at free row 4. <span class=G>Green</span>: column 19, just off the board, has partner row 18 (stone 21); that chain would put 21 off the board at (2,19). The table says: flip red. Step through it: every landing spot is forced.",
m1done="After move 1. Thirteen stones moved, all over the board, but the free lines changed only at the two ends of the chain. Column 2 became row 1 (= 2 + k), and row 4 became column 5 (= 4 − k). Every row and column between the corners is still full. At most 6 moves to go.",
m2opt="<b>Move 2.</b> k = 3. Four chains, all starting at the low corner. <span class=G>Green</span>: column 0 (off the board) → 14 → 30 → row 19 (above the board). <span class=P>Purple</span>: column 1 → 19 → 21 → 15 → 24 → 23 → 28 → row 20 (above the board). <span class=R>Red</span>: column 5 → 22 → row 17, the high corner's free row. <span class=B>Brown</span>: column 6 → 16 → 12 → row 5, low to low. The table says: flip red.",
m2done="Stone 22 jumped from the middle into row 17. The chain started at the low corner and ended at the high one. So the low corner now has four free rows (1, 2, 5, 8) and only two free columns (1, 6), and the high corner has no free row.",
m2slide="Slide every stone one step down and one step right along its own line. Row 1 and column 18 are empty, so nothing leaves the board.",
m2slid="Balanced again. Low corner: rows 1, 4, 7 and columns 1, 2, 7. High corner: row 18 and column 15. At most 1 move to go.",
m3opt="<b>Move 3.</b> k = −2. Three chains. <span class=G>Green</span>: column 7 → 15 → 16 → 20 → 17 → 19 → 23 → row 7, low to low. <span class=P>Purple</span>: column 19 (off the board) → 21 → 14 → 28 → 22 → row 4. <span class=R>Red</span>: column 15 → 30 → 26 → 12 → row 1, from the high corner to the low one. The table says: flip red.",
m3done="The chain ran from the high corner to the low one. The low corner now has two free rows (4, 7) and four free columns (1, 2, 3, 7).",
m3slide="Slide the other way: one step up and one step left.",
m3slid="Low corner: rows 1, 5, 8 and columns 1, 2, 6. High corner: row 14 and column 18. The crossings now include 6, 7, 10 (blue) and 32 (orange).",
fill="Put back 6 at (5,1), 7 at (1,6), 10 at (8,2) and 32 at (14,18). All 18 targets of <b>w</b> are used once.",
)
FS=build(S,'small',capS); FB=build(B,'big',capB)
# demo frame for section 2: small move 1 with full chain shown
m=S['moves'][0]
json.dump(dict(small=dict(n=S['n'],frames=FS),big=dict(n=B['n'],frames=FB),
               data=dict(small=S,big=B)),open('frames.json','w'))
print(len(FS),len(FB))
for f in FS: print(f['chip'],f.get('room'),f.get('depth'),f['caption'][:60])
