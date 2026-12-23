import cv2
import numpy as np

def resim_alma():
    YOL = "resim/image.jpg"
    gorsel = cv2.imread(YOL)

    if gorsel is None:
        print("image is empty")
        gorsel = np.zeros((300,400,3), dtype=np.uint8)
        cv2.rectangle(gorsel, (50,50), (350,250), (0, 165, 255), -1) #turuncu
        cv2.circle(gorsel, (200,150), 60, (255, 0, 0)) #mavi

    # resmin kunyesini elde etme
    yukseklik, genislik, kanal = gorsel.shape

    print("gorselin boyutlari:", gorsel.shape)
    print("gorselin yuksekligi:", yukseklik)
    print("gorselin genisligi:", genislik)
    print("gorselin kanal sayilari:", kanal)

    cv2.imshow("1.gorsel:", gorsel)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# def video_alma():

def kamera_alma():
    print("kamera fonskiyonu calismaya basladi...")
    kamera = cv2.VideoCapture(0)
    if not kamera.isOpened():
        print("kamera calismadi")
        return

    while True:
        ok, kare = kamera.read()
        if not ok:
            break
        kare = cv2.resize(kare, (400, 300))
        kare = cv2.flip(kare, 1)
        cv2.imshow("kamera calisiyor", kare)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    kamera.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    print("goruntu isleme workshop --> resim video kamera uygulamasi")
    resim_alma()
    kamera_alma()