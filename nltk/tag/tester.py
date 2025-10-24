import os

# Hardcode Java path for NLTK to find it
os.environ["JAVA_HOME"] = r"C:\Program Files\Temurin\jdk-21.0.6"
os.environ["PATH"] = os.path.join(os.environ["JAVA_HOME"], "bin") + ";" + os.environ["PATH"]

from stanford import StanfordNERTagger
from multiword import merge_multiword_labels

# Model and jar paths
model_path = "english.all.3class.distsim.crf.ser"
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
