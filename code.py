import cv2
import numpy as np
import matplotlib.pyplot as plt
from skimage.util import random_noise
import os

# setup folder
folder = os.path.dirname(__file__)
assets = os.path.join(folder, 'assets')

if not os.path.exists(assets):
    os.makedirs(assets)

# load gambar
img = cv2.imread(os.path.join(assets, 'foto.png'))

if img is None:
    print("gambar tidak ditemukan, cek assets/input.jpg")
    exit()

img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# tambah noise (biar ada yang diperbaiki)
noise = random_noise(img, mode='s&p', amount=0.05)
noise = (noise * 255).astype(np.uint8)

# perbaikan citra (median filter)
hasil = cv2.medianBlur(noise, 5)

# simpan hasil
cv2.imwrite(os.path.join(assets, 'noise.jpg'),
            cv2.cvtColor(noise, cv2.COLOR_RGB2BGR))

cv2.imwrite(os.path.join(assets, 'hasil.jpg'),
            cv2.cvtColor(hasil, cv2.COLOR_RGB2BGR))

print("hasil sudah disimpan di folder assets")

# tampilkan hasil
plt.figure(figsize=(8,6))

plt.subplot(1,3,1)
plt.title("Original")
plt.imshow(img)
plt.axis('off')

plt.subplot(1,3,2)
plt.title("Noise")
plt.imshow(noise)
plt.axis('off')

plt.subplot(1,3,3)
plt.title("Hasil (Median Filter)")
plt.imshow(hasil)
plt.axis('off')

plt.tight_layout()
plt.show()