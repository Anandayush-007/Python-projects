import numpy as np # type: ignore
from PIL import Image # type: ignore
def visual_cryptography(image_path):
    # Step 1: Load and convert to pure B&W
    img = Image.open(image_path).convert('1')  # '1' = 1-bit B&W
    img_array = np.array(img, dtype=np.uint8)  # 1=white, 0=black
    h, w = img_array.shape

    # Each pixel expands to 2x2 block → shares are double the size
    share1 = np.zeros((h * 2, w * 2), dtype=np.uint8)
    share2 = np.zeros((h * 2, w * 2), dtype=np.uint8)
    # Step 2 & 3: Generate shares
    patterns = [
        [(1,0),(0,1)],  # Pattern A and its complement
        [(0,1),(1,0)],  # Pattern B and its complement
    ]
    for i in range(h):
        for j in range(w):
            # Pick a random pattern for share 1
            pattern_idx = np.random.randint(0, 2)
            p = patterns[pattern_idx]
            # Share 1 gets the chosen pattern
            share1[i*2][j*2]     = p[0][0]
            share1[i*2][j*2+1]   = p[0][1]
            share1[i*2+1][j*2]   = p[1][0]
            share1[i*2+1][j*2+1] = p[1][1]

            if img_array[i][j] == 1:  # White pixel → same pattern
                share2[i*2][j*2]     = p[0][0]
                share2[i*2][j*2+1]   = p[0][1]
                share2[i*2+1][j*2]   = p[1][0]
                share2[i*2+1][j*2+1] = p[1][1]
            else:  # Black pixel → complementary pattern
                share2[i*2][j*2]     = 1 - p[0][0]
                share2[i*2][j*2+1]   = 1 - p[0][1]
                share2[i*2+1][j*2]   = 1 - p[1][0]
                share2[i*2+1][j*2+1] = 1 - p[1][1]

    # Step 4: Recombine using OR (OR of inverted = NAND → use XOR for clarity)
    # We work in 0=black, 1=white space, OR means: white if either is white
    recombined = np.logical_or(share1, share2).astype(np.uint8)

    # Save results (convert 0/1 → 0/255 for image saving)
    Image.fromarray(share1 * 255).save('share1.png')
    Image.fromarray(share2 * 255).save('share2.png')
    Image.fromarray(recombined * 255).save('recombined.png')

    print("Done! share1.png, share2.png, recombined.png saved.")
# Run it
visual_cryptography('your_image.png')

