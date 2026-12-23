import cv2

def encode(data):
    encoding = ''
    count = 1
    prev_char = ''

    for var in data:
        if var != prev_char:
            if prev_char != '':
                encoding += str(count) + '(' + str(prev_char) + ')'
                count = 1
            prev_char = var
        else:
            count += 1
    encoding += str(count) + '(' + str(prev_char) + ')'
    return encoding

image = cv2.imread('img.png', cv2.IMREAD_GRAYSCALE)
ii = image.flatten()
print("Decoded Data: ", len(ii))
encodedData = encode(ii)
print("Encoded Data: ", len(encodedData))

