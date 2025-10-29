from stanford import StanfordNERTagger
from multiword import merge_multiword_labels

#trained model for named entities
model_path = "english.all.3class.distsim.crf.ser"
#recognizes the named entity
jar_path = "stanford-ner.jar"

stan = StanfordNERTagger(model_path, jar_path)

testers = [
    ["New York", "Is", "Nice"],
    ["Toronto", "Has", "People"],
    ["San Francisco", "Has", "Tech"]
]

for sent in testers:
    print(f"Input: {sent}")
    tagged = stan.tag(sent)
    print(f"Output: {tagged}")