import cv2
import numpy as np

YOL = "resim/image.jpg"
gorsel = cv2.imread(YOL)

if gorsel is None:
    print("image is empty")
    gorsel = np.zeros((300,400,3), dtype=np.uint8)
    cv2.rectangle(gorsel, (50,50), (350,250), (0, 165, 255), -1) #turuncu
    cv2.circle(gorsel, (200,150), 60, (255, 0, 0)) # mavi

# resmin kunyesini elde etme
yukseklik, genislik, kanal = gorsel.shape

print("gorselin boyutlari:", gorsel.shape)
print("gorselin yuksekligi:", yukseklik)
print("gorselin genisligi:", genislik)
print("gorselin kanal sayilari:", kanal)

pencere_adi = "1.gorsel:"
cv2.namedWindow(pencere_adi, cv2.WINDOW_NORMAL)
cv2.resizeWindow(pencere_adi, 1000, 700)

cv2.imshow(pencere_adi, gorsel)
cv2.waitKey(0)
cv2.destroyAllWindows()