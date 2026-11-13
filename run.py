import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from src.pipeline import load_data, blend, gate_adjust, comp_score, submission

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--data-dir',type=Path,default=Path('data'))
    parser.add_argument('--output-dir',type=Path,default=Path('outputs'))
    args=parser.parse_args()
    from src.models import train_components
    train,test=load_data(args.data_dir)
    parts=train_components(train,test)
    args.output_dir.mkdir(parents=True,exist_ok=True)
    for split,df in [('oof',train),('test',test)]:
        base=blend(*(parts[f'{m}_{split}'] for m in ['cat13','tabpfn','et2']))
        parts[f'champion_{split}']=gate_adjust(base,df)
    print('OOF F1, AUC, score:',comp_score(train.is_climate_sensitive,parts['champion_oof']))
    submission(test,parts['champion_test'],pd.read_csv(args.data_dir/'SampleSubmission.csv')).to_csv(args.output_dir/'submission.csv',index=False)
    np.savez(args.output_dir/'predictions.npz',**parts)

if __name__=='__main__': main()
