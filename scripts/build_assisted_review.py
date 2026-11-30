"""Package explicitly AI-assisted draft labels; preserve every existing worksheet entry."""
from pathlib import Path
import csv,hashlib,json,collections
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'data/label_review/v1'
OUT=ROOT/'data/machine_assistance/post_text_review_v1'
LABELS={'P':'positive','N':'negative','U':'neutral','X':'exclude'}

def read(path):
    with path.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
def write(path,rows):
    with path.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def run():
    source=ROOT/'data/processed/sentiment_cleaned.csv';data=read(source)
    decisions={}
    for line in (OUT/'annotation_decisions.txt').read_text().splitlines():
        record,code,reason=line.split('|',2);assert record not in decisions
        decisions[record]=(LABELS[code],reason)
    assert set(decisions)=={r['source_record'] for r in data}
    assert len(decisions)==710
    assignments={r['source_record']:r for r in read(SOURCE/'assignment_manifest.csv')}
    # Semantic judgments were authored from the displayed ID/text list, not a fitted classifier or label lookup.
    prior={r['source_record']:r for r in read(SOURCE/'pilot_yizhou.csv') if r['reviewed_sentiment'].strip()}
    flagged=set(str(i) for i in [11,14,15,19,25,27,28,29,32,37,39,50,52,53,55,68,70,71,94,118,131,145,158,
        198,199,201,203,204,208,209,213,214,218,219,221,223,224,228,230,231,232,233,237,238,240,242,243,247,
        254,255,261,262,263,266,272,280,309,319,331,335,336,339,342,343,357,358,359,371,373,376,382,384,
        395,399,400,402,412,417,435,451,459,463,469,471,486,491,496,508,512,523,524,525,531,539,540,544,
        549,554,555,556,558,560,561,566,567,569,571,575,579,581,582,583,584,586,587,589,590,593,594,595,
        600,601,602,603,609,617,618,623,625,630,632,639,644,646,647,649,650,653,655,657,658,659,661,662,
        663,664,665,666,669,670,671,672,674,675,677,679,681,682,683,699,707,708,709,710,717,718,719])
    candidates=[]
    for row in data:
        rid=row['source_record'];label,reason=decisions[rid];old=prior.get(rid,{}).get('reviewed_sentiment','')
        candidates.append({'source_record':rid,'text':row['text'],'ai_suggested_sentiment':label,
            'ai_suggested_note':reason,'existing_yizhou_pilot_label':old,
            'differs_from_existing_label':bool(old and old!=label),
            'priority_for_discussion':rid in flagged or label=='exclude' or bool(old and old!=label),
            'review_status':'AI suggestion; human confirmation pending','confirmed_sentiment':'',
            'confirmation_note':'','confirmed_by':'','confirmed_on':''})
    write(OUT/'all_posts_suggestions.csv',candidates)
    write(OUT/'discussion_queue.csv',[r for r in candidates if r['priority_for_discussion']])
    write(OUT/'existing_label_comparison.csv',[r for r in candidates if r['existing_yizhou_pilot_label']])
    snapshots={};preservedlabels=0;filledlabels=0;fillednotes=0;files=[]
    names=['pilot_yizhou.csv','pilot_liwen.csv','a_yizhou.csv','a_liwen.csv','b_liwen.csv','b_yuwei.csv','c_yuwei.csv','c_yizhou.csv','adjudication_template.csv']
    for name in names:
        path=SOURCE/name;snapshots[name]=hashlib.sha256(path.read_bytes()).hexdigest();rows=read(path);output=[]
        for row in rows:
            rid=row['source_record'];label,reason=decisions[rid]
            note_key='decision_note' if name=='adjudication_template.csv' else 'review_note'
            oldlabel=row['reviewed_sentiment'];oldnote=row[note_key]
            if oldlabel.strip():preservedlabels+=1
            else:filledlabels+=1;row['reviewed_sentiment']=label
            if not oldnote.strip():
                fillednotes+=1
                if oldlabel.strip() and oldlabel.strip()!=label:
                    row[note_key]='[AI note; existing label preserved] The existing '+oldlabel+' decision needs discussion. AI proposes '+label+': '+reason
                else:row[note_key]='[AI draft; not independently human-reviewed] '+reason
            row.update({'decision_origin':'existing user entry' if oldlabel.strip() else 'AI suggestion',
                'note_origin':'existing user entry' if oldnote.strip() else 'AI suggestion',
                'ai_suggested_sentiment':label,'review_status':'Human confirmation pending; not adjudicated',
                'confirmed_by':'','confirmed_on':''})
            output.append(row)
        write(OUT/name,output);files.append({'file':name,'rows':len(output)})
        # Verify original cells, ordering and IDs; fill only blank decision/note cells.
        for a,b in zip(read(path),read(OUT/name)):
            for key,value in a.items():
                if key not in ['reviewed_sentiment',note_key] or value.strip():assert b[key]==value,(name,a['source_record'],key)
        assert len(rows)==len(output)
    for name in ['assignment_manifest.csv','assignment_coverage.csv']:
        (OUT/name).write_bytes((SOURCE/name).read_bytes())
    groups=collections.defaultdict(set)
    for row in data:groups[row['text_group_id']].add(decisions[row['source_record']][0])
    assert all(len(v)==1 for v in groups.values())
    assert all(hashlib.sha256((SOURCE/n).read_bytes()).hexdigest()==sha for n,sha in snapshots.items())
    manifest={'date':'2026-11-30','source_commit':'9ea54b30db977bec4236441f0e6414f7566c18b3',
        'author':'OpenAI Codex assistant','method':'Direct semantic annotation of all 710 displayed post texts, with per-post rationale; no classifier predictions or supplied emotion labels used as annotation inputs',
        'status':'AI-assisted draft; human confirmation and adjudication pending',
        'independent_review':False,'human_approval_claimed':False,'agreement_statistics_computed':False,
        'human_confirmations_created':0,'unique_posts':710,'suggested_label_counts':dict(collections.Counter(v[0] for v in decisions.values())),
        'files':files,'existing_labels_preserved':preservedlabels,'blank_label_cells_filled_in_copies':filledlabels,
        'blank_note_cells_filled_in_copies':fillednotes,'discussion_queue_posts':sum(r['priority_for_discussion'] for r in candidates),
        'existing_label_disagreements':sum(r['differs_from_existing_label'] for r in candidates),
        'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'original_worksheet_hashes':snapshots,
        'do_not_use_as_final_reviewed_targets':True}
    (OUT/'package_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    checks={'status':'passed','checks':['710 unique source IDs have a suggested label and specific rationale',
        'Nine draft forms cover all original rows with identical IDs, order and post text',
        'All 14 pre-existing label cells preserved; no original files modified',
        'Every draft decision and note cell populated; all origins identified',
        'Suggestions agree across identical normalized text groups',
        'All confirmation fields remain blank; no independent agreement or human approval claimed'],
        'source_hashes_verified':True}
    (OUT/'validation.json').write_text(json.dumps(checks,indent=2)+'\n')
    print(json.dumps(manifest,indent=2))
if __name__=='__main__':run()
