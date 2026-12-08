from pathlib import Path
import argparse
from film import segment
from story import OPEN
def engine(name,size):
    if name=='intro':
        from overture.film import Engine
    else:
        from cascade.film import Engine
    return Engine(*size)
if __name__=='__main__':
    parser = argparse.ArgumentParser(description='Render the opening or cascade sequence.')
    parser.add_argument('name', choices=('intro', 'cascade'))
    parser.add_argument('review', nargs='?', help='Render review stills.')
    parser.add_argument('--from-sec', type=float, default=0.)
    parser.add_argument('--to-sec', type=float)
    parser.add_argument('--out')
    parser.add_argument('--samples', type=int, default=3)
    args = parser.parse_args()
    name = args.name
    review = args.review is not None
    Path('work').mkdir(exist_ok=True)
    e=engine(name,(800,360) if review else (1920,864))
    if review:
        seq=[9.04,16.2,19.1,22.2] if name=='intro' else [6.8,8.75,10.75,17.77,20.23]
        for i,t in enumerate(seq):
            e.still(t).save(f'work/{name}{i}.jpg')
    else:
        end = args.to_sec if args.to_sec is not None else (OPEN if name == 'intro' else 21.9)
        segment(e, args.from_sec, end, args.out or f'work/{name}.mp4', args.samples)
