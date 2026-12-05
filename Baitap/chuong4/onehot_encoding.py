import pandas as pd
text = "both good and distinctive;" \
" good but not distinctive " \
"distinctive but not good or " \
"neither good nor distinctive"
text_split=text.split()

df=pd.DataFrame({'text': text_split})
one_hot=pd.get_dummies(df['text'])
df=pd.concat([df, one_hot], axis=1)
print(df)