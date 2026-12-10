"""Check synthetic consent event traces without performing outreach."""
import re

def analyze(rows):
    if not isinstance(rows,list) or len(rows)>50000: raise ValueError('invalid event list')
    state={}; violations=[]; sends=0; previous=0
    for row in rows:
        if not isinstance(row,dict) or set(row)!={'seq','subject','channel','event'}: raise ValueError('invalid row')
        seq,subject,channel,event=(row[k] for k in ('seq','subject','channel','event'))
        if type(seq) is not int or not previous<seq<=10**12: raise ValueError('events must be strictly ordered')
        previous=seq
        if not isinstance(subject,str) or not re.fullmatch(r'subject-[0-9]{1,12}',subject) or channel not in ('email','sms','voice') or event not in ('grant','withdraw','send'): raise ValueError('invalid event')
        key=(subject,channel)
        if event=='send':
            sends+=1
            if not state.get(key,False): violations.append(seq)
        else: state[key]=(event=='grant')
    return {'events':len(rows),'sends':sends,'unauthorized_send_sequences':violations,'active_consent_pairs':sum(state.values())}


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('duplicate JSON key')
        result[key] = value
    return result


def main():
    import argparse
    import json
    from pathlib import Path
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    args = parser.parse_args()
    try:
        if not args.input.is_file():
            raise ValueError('regular input file required')
        with args.input.open('rb') as handle:
            data = handle.read(2_000_001)
        if len(data) > 2_000_000:
            raise ValueError('input too large')
        result = analyze(json.loads(data, object_pairs_hook=_unique_object))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (OSError, ValueError, TypeError, OverflowError, RecursionError) as exc:
        parser.exit(2, f'Invalid input: {type(exc).__name__}\n')


if __name__ == '__main__':
    main()
