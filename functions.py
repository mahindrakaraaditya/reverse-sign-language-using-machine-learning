from tensorflow.keras.models import load_model
import numpy as np
import matplotlib.pyplot as plt
import pickle


global embeddings, em_dct
with open(r'embeddings.pkl', 'rb') as file:
        embeddings = pickle.load(file)
        
em_dct = {'A': 0,'B': 1,'C': 2,'D': 3,'E': 4,'F': 5,'G': 6,'H': 7,'I': 8,'J': 9,'K': 10,
                'L': 11,'M': 12,'N': 13,'O': 14,'P': 15,'Q': 16,'R': 17,'S': 18,'T': 19,'U': 20,'V': 21,'W': 22,'X': 23,'Y': 24,'Z': 25}


def generate_image(letter):
    generator_model = load_model(f'weights/generator_model_{letter}.h5')
    latent_space = np.random.normal(0, 2, size=(1, 1))
    embedding = embeddings[em_dct[letter]]
    generated_image, _ = generator_model.predict([np.expand_dims(embedding, axis=0), latent_space])
    plt.figure()
    plt.axis('off')
    plt.imshow(generated_image.squeeze())
    plt.savefig('generated_image/generated_img.jpg')
