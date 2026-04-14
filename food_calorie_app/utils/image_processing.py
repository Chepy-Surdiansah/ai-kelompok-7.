import cv2

def load_image(path):

    image = cv2.imread(path)

    if image is None:
        raise Exception("Image not found")

    return image


def draw_label(img, text, x, y):

    cv2.putText(
        img,
        text,
        (x, y),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0,255,0),
        2
    )

    return img