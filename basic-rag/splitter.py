from langchain_text_splitters import (RecursiveCharacterTextSplitter, 
                                      CharacterTextSplitter, 
                                      MarkdownTextSplitter)

SAMPLE_TEXT = """
In a small village surrounded by green hills, there lived a young carpenter named Arjun. He was skilled with wood, but he dreamed of creating something extraordinary that people would remember for generations.

One day, while walking through a forest, Arjun found an old oak tree that had fallen during a storm. Most villagers saw it as firewood, but Arjun saw potential. He decided to carve a grand bridge across the river that divided the village.

The work was difficult. Some people laughed at him. Others said the river was too wide and the wood would never last. Yet Arjun continued, waking before sunrise and working until the stars appeared.

Months passed. There were days when heavy rain damaged his progress and days when he wanted to quit. But each challenge taught him something new. He strengthened the design, improved his skills, and became more determined.

Finally, after a year of effort, the bridge was complete. The villagers gathered to see it. Not only was it strong and beautiful, but it also connected two parts of the village that had been separated for decades. Farmers could transport goods more easily, children could reach school faster, and families could visit one another without taking long detours.

As people crossed the bridge, they praised Arjun's craftsmanship. But he simply smiled and said, “The bridge is not made from wood alone. It is made from patience, learning, and the decision to continue when things become difficult.”

Years later, the bridge remained standing. Travelers admired it, and young craftsmen came to learn its story. Arjun's greatest achievement was not the bridge itself—it was proving that a great dream becomes reality when someone works on it one day at a time.

"""

def recursive_splitter():
     splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50,separators=["\n\n", "\n", " ", ""])
     chunks = splitter.split_text(SAMPLE_TEXT)
     print("Original Length of Sample Text: ", len(SAMPLE_TEXT))
     print(f"Number of chunks : {len(chunks)}")
     print(f"Chunk Sizes : {[len(c) for c in chunks]}")
    

recursive_splitter()
     



