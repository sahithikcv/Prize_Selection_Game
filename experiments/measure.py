import sys, random
sys.dont_write_bytecode=True
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1]))
from game_logic import GreedyPlayer, WeightedPlayer, AdaptivePlayer, Player
from analysis import GameRunner
class Optimal(Player):
    def decide(self,a):
        n=len(a); d=a[:]
        for L in range(2,n):
            d=[max(a[i]-d[i+1], a[i+L-1]-d[i]) for i in range(n-L+1)]
        if n==1: return 'left'
        return 'left' if a[0]-d[1] >= a[-1]-d[0] else 'right'
K=dict(Greedy=GreedyPlayer,Weighted=WeightedPlayer,Adaptive=AdaptivePlayer,Optimal=Optimal)
def run(a,b,games,n):
    random.seed(0); r=GameRunner(K[a](a),K[b](b))
    for _ in range(games): r.play_single_game([random.randint(1,1000) for _ in range(n)])
    res=r.get_results()
    w=sum(x.player1_score>x.player2_score for x in res); l=sum(x.player1_score<x.player2_score for x in res)
    print(f'n={n:4} {a:8} first vs {b:8}: first wins {100*w/games:5.1f}%  second {100*l/games:5.1f}%  games={games}')
for n in (10,100):
    g=2000 if n==10 else 300
    for a,b in [('Greedy','Greedy'),('Greedy','Weighted'),('Greedy','Adaptive'),('Weighted','Adaptive'),('Weighted','Greedy'),('Adaptive','Greedy'),('Optimal','Greedy'),('Greedy','Optimal')]: run(a,b,g,n)
