import skimage as ski
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import cv2
import numpy as np
from PIL import Image

img = ski.data.camera()

plt.imshow(img, cmap=plt.cm.gray)
plt.show()

img2 = Image.fromarray(img)

plt.imshow(img2, cmap=cm.Greys_r)
plt.show()

cv2.imwrite('new_image.jpg', img)

img2.save('new_image2.jpg')

print(img.shape)
print(img)

img_array = np.array(img2)

print(img_array.shape)
print(img_array)
