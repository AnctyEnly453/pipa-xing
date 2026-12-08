from pathlib import Path
text=Path('articulation.py').read_text().split('for idx,e in enumerate')[0]
text=text[:text.index('import voices')]+'''sr=48000
rate,melody=read('../work/other.wav',mmap=True)
rng=np.random.default_rng(692)
'''+text[text.index('def time'):]
text=text.replace('    signal=np.zeros_like(t)','''    if grace=='glide':
        u=np.clip(t/.215,0.,1.)
        pitch=2.**((-1.85+1.85*u*u*(3.-2.*u)+.075*np.sin(33.*t))/12.)
        phase=2*pi*f*np.cumsum(pitch)/sr
    elif grace=='catch':
        pitch=2.**((-.49*np.exp(-t/.045)+.13*np.sin(59.*t))/12.)
        phase=2*pi*f*np.cumsum(pitch)/sr
    signal=np.zeros_like(t)''')
Path('timbre.py').write_text(text)
