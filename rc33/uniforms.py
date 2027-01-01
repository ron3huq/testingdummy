"""Use RC30's existing kit pipeline with one palette per uniform."""
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'kitbuilder'))
import kitbuild
assets,kits=map(lambda arg:Path(arg).resolve(),sys.argv[1:])
gw,K,CPK=kitbuild.setup(assets)
# Builder reads opts once per club. Select colors from the corresponding input PNG.
original=K.texture
images={kitbuild.b64(p):json.loads(p.with_suffix('.json').read_text()) for p in kits.glob('*/*.png')}
assert len(images)==48
def themed(req):
    return original(dict(req,**images[req['front']]))
K.texture=themed
import etcpak
def encode(img,alpha):
    impl=etcpak.compress_etc2_rgba if alpha else etcpak.compress_etc2_rgb
    return impl(img.convert('RGBA').tobytes(),*img.size)
K._encode=encode
kitbuild.build(assets,kits)
