"""Draw the cleaned-corpus country counts on a Natural Earth world map.

Run from any working directory: python scripts/plot_world_post_counts.py
Requires NumPy and Matplotlib. Uses only vendored reference geography; no network access.
"""
from pathlib import Path
from collections import Counter
import csv, json, hashlib, sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Patch, Ellipse
from matplotlib.colors import ListedColormap, BoundaryNorm

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'presentation/final'
ISO = {'USA':'USA','UK':'GBR','Canada':'CAN','Australia':'AUS','India':'IND','Brazil':'BRA',
       'France':'FRA','Japan':'JPN','Germany':'DEU','Italy':'ITA','South Africa':'ZAF',
       'Greece':'GRC','Spain':'ESP','Netherlands':'NLD','Sweden':'SWE','Switzerland':'CHE',
       'Denmark':'DNK','Belgium':'BEL','Czech Republic':'CZE','Portugal':'PRT','Austria':'AUT',
       'Jordan':'JOR','Peru':'PER','Maldives':'MDV','China':'CHN','Cambodia':'KHM','Norway':'NOR',
       'Colombia':'COL','Ireland':'IRL','Jamaica':'JAM','Kenya':'KEN','Thailand':'THA'}
COLORS = ['#e7d8f0','#c4a3d8','#a36bbf','#8240a9','#650b92','#3f065f']
BOUNDS = [1,2,6,21,71,141,185]
NODATA = '#e3e3e7'


def project(points):
    """Mollweide equal-area projection, returning plain vector coordinates."""
    coords = np.deg2rad(np.asarray(points,dtype=float))
    lon,lat = coords[...,0],coords[...,1]
    theta = lat.copy()
    for _ in range(15):
        denom = 2+2*np.cos(2*theta)
        step = np.divide(2*theta+np.sin(2*theta)-np.pi*np.sin(lat),denom,
                         out=np.zeros_like(theta),where=np.abs(denom)>1e-10)
        theta -= step
    theta = np.where(np.abs(lat)>np.pi/2-1e-8,np.sign(lat)*np.pi/2,theta)
    return np.stack([2*np.sqrt(2)/np.pi*lon*np.cos(theta),np.sqrt(2)*np.sin(theta)],axis=-1)


def run():
    source = ROOT/'data/processed/sentiment_cleaned.csv'
    reference = ROOT/'data/reference/world_countries_natural_earth.geojson'
    with source.open(newline='') as f:
        raw = list(csv.DictReader(f))
    counts = Counter('UK' if row['country'].strip() == 'Scotland' else row['country'].strip() for row in raw)
    assert len(raw) == 710 and sum(counts.values()) == 710 and len(counts) == 32
    assert set(counts) == set(ISO), 'Every observed geography needs an explicit map match.'
    with (ROOT/'reports/final/country/label_independent/tables/country_counts.csv').open() as f:
        published = {r['country_analysis']:int(r['posts']) for r in csv.DictReader(f)}
    assert dict(counts) == published
    features = json.loads(reference.read_text())['features']
    present = {f['properties']['ADM0_A3'] for f in features}
    assert set(ISO.values()) <= present
    by_iso = {ISO[k]:v for k,v in counts.items()}
    ordered = sorted(counts.items(), key=lambda x:(-x[1],x[0]))
    table = OUT/'data/world_post_counts.csv'
    with table.open('w',newline='') as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow(['country_group','map_code','posts','share_of_710_posts_pct'])
        for name,n in ordered:writer.writerow([name,ISO[name],n,f'{n/710*100:.6f}'])
    plt.rcParams.update({'font.family':'DejaVu Sans','svg.fonttype':'none','font.size':11})
    cmap = ListedColormap(COLORS); norm = BoundaryNorm(BOUNDS,cmap.N)
    fig = plt.figure(figsize=(18,10),facecolor='white')
    ax = fig.add_axes([.025,.34,.735,.51])
    ax.set_aspect('equal');ax.set_xlim(-2.84,2.84);ax.set_ylim(-1.42,1.42);ax.axis('off')
    ax.add_patch(Ellipse((0,0),4*np.sqrt(2),2*np.sqrt(2),facecolor='#faf9fc',edgecolor='#d4ccd9',linewidth=.8))
    for lon in range(-150,180,30):
        xy=project(np.column_stack([np.full(181,lon),np.linspace(-90,90,181)]));ax.plot(*xy.T,color='#ddd8e3',lw=.45,alpha=.55,zorder=1)
    for lat in range(-60,90,30):
        xy=project(np.column_stack([np.linspace(-180,180,361),np.full(361,lat)]));ax.plot(*xy.T,color='#ddd8e3',lw=.45,alpha=.55,zorder=1)
    inset = fig.add_axes([.035,.087,.285,.255])
    inset.set_facecolor('#faf9fc');inset.set_xlim(-13,37);inset.set_ylim(34,72)
    inset.set_aspect('equal');inset.set_xticks([]);inset.set_yticks([])
    for spine in inset.spines.values():spine.set_edgecolor('#c6b4d4')
    inset.set_title('Europe detail',loc='left',fontweight='bold',fontsize=13,color='#57068c',pad=9)
    for feature in features:
        p = feature['properties']; code = p['ADM0_A3']
        if code == 'ATA': continue
        n = by_iso.get(code,0);color = cmap(norm(n)) if n else NODATA
        geom = feature['geometry']; polygons = geom['coordinates'] if geom['type']=='MultiPolygon' else [geom['coordinates']]
        for polygon in polygons:
            ring = np.asarray(polygon[0])
            ax.add_patch(Polygon(project(ring),facecolor=color,edgecolor='white',linewidth=.35,zorder=2))
            inset.add_patch(Polygon(ring,facecolor=color,edgecolor='white',linewidth=.5,zorder=2))
    for name,lon,lat,offset in [('USA',-100,39,(-15,-37)),('Canada',-105,61,(-10,12)),
                               ('UK',-2,55,(-64,26)),('India',79,23,(28,-8)),('Australia',134,-25,(0,-35))]:
        ax.annotate(f'{name}  {counts[name]}',xy=project([lon,lat]),xytext=offset,textcoords='offset points',
                    fontsize=12,fontweight='bold',color='#3f065f',ha='center',va='center',zorder=5,
                    bbox=dict(boxstyle='round,pad=.35',fc='white',ec='#d4c3df',lw=.7),
                    arrowprops=dict(arrowstyle='-',color='#7a5b8c',lw=.8))
    mdv = next(f for f in features if f['properties']['ADM0_A3']=='MDV')['properties']
    ax.scatter(*project([mdv['LABEL_X'],mdv['LABEL_Y']]),s=17,facecolor=COLORS[0],edgecolor='#57068c',linewidth=.8,zorder=5)
    ax.annotate('Maldives  1',xy=project([mdv['LABEL_X'],mdv['LABEL_Y']]),xytext=(-10,-32),
                textcoords='offset points',fontsize=10,ha='center',color='#57068c',zorder=5,
                arrowprops=dict(arrowstyle='-',color='#7a5b8c',lw=.7))
    fig.text(.04,.945,'Where are the posts in our sample?',fontsize=29,fontweight='bold',color='#57068c')
    fig.text(.04,.906,'710 cleaned posts across 32 country groups · all dates · includes sentiment exclusions',fontsize=15,color='#514759')
    key = fig.add_axes([.36,.12,.36,.17]);key.axis('off')
    handles = [Patch(facecolor=c,edgecolor='#d7ccdf',label=t) for c,t in zip(COLORS,['1','2–5','6–20','21–70','71–140','141–184'])]
    handles.append(Patch(facecolor=NODATA,edgecolor='#c8c8cf',label='0 in this dataset'))
    key.legend(handles=handles,title='Number of posts · discrete color ranges',loc='upper left',frameon=False,
               ncol=2,fontsize=11,title_fontsize=12,labelspacing=.9,columnspacing=2,handlelength=1.8)
    rank = fig.add_axes([.785,.11,.20,.74]);rank.axis('off')
    rank.text(0,1.03,'Exact counts',fontweight='bold',fontsize=15,color='#57068c',transform=rank.transAxes)
    rank.text(.98,1.03,'Posts',fontsize=11,color='#6b6073',ha='right',transform=rank.transAxes)
    for i,(name,n) in enumerate(ordered):
        y = .985-i*.0298
        if i%2 == 0:rank.axhspan(y-.013,y+.017,color='#f4eff8',zorder=0)
        rank.text(.025,y,name,va='center',fontsize=10.5,color='#302537',transform=rank.transAxes)
        rank.text(.975,y,str(n),ha='right',va='center',fontsize=10.5,fontweight='bold',color='#57068c',transform=rank.transAxes)
    rank.set_ylim(0,1);rank.set_xlim(0,1)
    fig.text(.04,.049,'UK includes Scotland (1 post). Maldives is marked because its islands are small at this scale.',fontsize=11,color='#5e5366')
    fig.text(.04,.025,'Synthetic sample counts, not population or cultural differences. Boundaries: Natural Earth (public domain); geographic shapes are for visualization.',fontsize=10.5,color='#5e5366')
    stem = OUT/'figures/07_world_post_counts'
    for ext in ['png','svg']:
        fig.savefig(stem.with_suffix('.'+ext),dpi=220,facecolor='white')
    plt.close(fig)
    manifest_file=OUT/'figure_manifest.json';manifest=json.loads(manifest_file.read_text())
    manifest=[x for x in manifest if x['figure']!='07_world_post_counts']
    manifest.append({'figure':'07_world_post_counts','caption':'710 cleaned posts across 32 country groups, including sentiment exclusions. UK includes Scotland (1 post). Discrete color ranges; Maldives also has a visibility marker. Synthetic sample, not population coverage.','sources':['data/processed/sentiment_cleaned.csv','data/reference/world_countries_natural_earth.geojson','presentation/final/data/world_post_counts.csv']})
    manifest_file.write_text(json.dumps(manifest,indent=2)+'\n')
    result={'render_runtime':{'python':sys.version.split()[0],'matplotlib':matplotlib.__version__,'numpy':np.__version__},'posts':sum(counts.values()),'country_groups':len(counts),'mapped_groups':len(counts),'unmatched':[],
            'scotland_posts':sum(r['country'].strip()=='Scotland' for r in raw),'uk_including_scotland':counts['UK'],
            'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
            'geography_sha256':hashlib.sha256(reference.read_bytes()).hexdigest(),
            'figure_files':[str(stem.with_suffix('.'+ext).relative_to(ROOT)) for ext in ['png','svg']]}
    (ROOT/'reports/final/integration/world_map_validation.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__':run()
