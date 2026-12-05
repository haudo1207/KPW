import sklearn.feature_extraction.text import CountVectorizer
text = ["The quick brown fox jumps over the lazy dog and",
         "Never jump over the lazy dog quickly"]
vect=CountVectorizer()
X=vect.fit_transform(text)
print("Words in dictionary: ", list(vect.get_feature_names_out()))
print("Vector Bag-of-Word: \n", X.toarray())
