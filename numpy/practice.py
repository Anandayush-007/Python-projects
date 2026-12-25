# import numpy as np
# a=np.array([1,2,3,4])
# a=a%2
# a=np.sin(a)
# print(a)

# import numpy as np
# a = np.array([[1,2,3],[4,5,6]])
# print (a)

# import numpy as np
# x=np.ones((3,3))
# a=np.full_like(x,5)
# a=np.full((5,5),5)
# print(a)


# import numpy as np
# a=np.ones((2,4))
# b=np.full((4,2),5)
# c=np.matmul(a,b)
# d=np.linalg.det(c)
# print(a)
# print(b)
# print(c)
# print(d)


# from PIL import Image
# image_1 = Image.open('your_image.png')
# image_1.show()


# import numpy as np
# from PIL import Image

# def visual_cryptography(image_path):
#     # Load image as black & white (True/False array)
#     img = np.array(Image.open(image_path).convert('1'))  # True=white, False=black

#     # Randomly generate share1 (just random noise)
#     share1 = np.random.randint(0, 2, img.shape, dtype=np.uint8)

#     # share2 = share1 where white, flipped share1 where black
#     share2 = np.where(img, share1, 1 - share1).astype(np.uint8)

#     # Overlay = OR of both shares
#     recombined = np.logical_or(share1, share2).astype(np.uint8)

#     # Save all three
#     for name, arr in [('share1', share1), ('share2', share2), ('recombined', recombined)]:
#         Image.fromarray(arr * 255).save(f'{name}.png')

#     print("Done! share1.png, share2.png, recombined.png saved.")

# visual_cryptography('your_image.png')

