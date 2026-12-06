# One line of Python that solves a maze: a recursive lambda depth-first
# search finds the path from S to G, then the maze is reprinted with the
# solved route marked with * characters. No input, no network, no files
# besides the entry it writes.
import os

LINE = r"""m=('#########','#S#     #','# # ### #','# # #   #','# # # ###','#   #  G#','#########');f=lambda p,s:[p] if m[p[0]][p[1]]=='G' else next(([p]+r for d in[(0,1),(1,0),(0,-1),(-1,0)] for q in[(p[0]+d[0],p[1]+d[1])] if q not in s and m[q[0]][q[1]]!='#' for r in[f(q,s|{q})] if r),None);p=f((1,1),{(1,1)});print('\n'.join(''.join('*' if (r,c) in p and ch not in 'SG' else ch for c,ch in enumerate(w)) for r,w in enumerate(m)))"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(LINE)
