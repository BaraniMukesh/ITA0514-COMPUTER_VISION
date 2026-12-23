"""Task 4: 4-, 8- and mixed (m) connectivity on a binary example."""
import cv2, numpy as np
from collections import deque
binary=np.zeros((12,12),np.uint8)
binary[2,2]=binary[3,3]=binary[4,4]=255
binary[8,2]=binary[8,3]=binary[9,2]=255
n4, lab4, st4, _=cv2.connectedComponentsWithStats(binary, connectivity=4)
n8, lab8, st8, _=cv2.connectedComponentsWithStats(binary, connectivity=8)
# Explicit m-adjacency BFS: diagonal neighbours connect only if their
# two common 4-neighbours are both background.
h,w=binary.shape
seen=np.zeros_like(binary,bool); components=[]
N4=[(-1,0),(1,0),(0,-1),(0,1)]
N8=N4+[(-1,-1),(-1,1),(1,-1),(1,1)]
for y in range(h):
 for x in range(w):
  if binary[y,x] and not seen[y,x]:
   q=deque([(y,x)]); seen[y,x]=True; comp=[]
   while q:
    cy,cx=q.popleft(); comp.append((cy,cx))
    for dy,dx in N8:
     ny,nx=cy+dy,cx+dx
     if not(0<=ny<h and 0<=nx<w) or not binary[ny,nx] or seen[ny,nx]: continue
     if dy and dx:
      common=[(cy,nx),(ny,cx)]
      if any(binary[py,px] for py,px in common): continue
     seen[ny,nx]=True; q.append((ny,nx))
   components.append(comp)
print("Foreground components using 4-connectivity:",n4-1)
print("Foreground components using 8-connectivity:",n8-1)
print("Foreground components using m-connectivity:",len(components))
print("Example Euclidean distance for 3-4-5 triangle:",5.0)
print("City-block distance:",abs(3)+abs(4),"Chessboard distance:",max(3,4))
cv2.imwrite("outputs/task4_binary_pattern.png",binary)
