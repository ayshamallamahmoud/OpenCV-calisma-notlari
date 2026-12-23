# Görüntü İşleme Workshop / Image Processing Workshop

**TR**  
Bu klasör, görüntü işleme atölyesinde yazılan ders scriptlerini içerir. Her dosya tek bir konuyu çalıştırır ve sonucu bir OpenCV penceresinde gösterir. Ekran görüntüleri `screenshots/` klasöründedir ve aşağıda ilgili dersin altında yer alır.

**EN**  
This folder holds the scripts written in the image-processing workshop. Each file runs one topic and shows the result in an OpenCV window. Screenshots live in `screenshots/` and are shown under the matching lesson below.

## Nasıl çalıştırılır / How to run

**TR**  
Komutları **bu klasörün içinden** ve projenin sanal ortamıyla çalıştırın. Sistemdeki `python` komutu OpenCV kurulu olmayan kuruluma gidebilir.

```powershell
cd Goruntu_Isleme_Dersleri
..\.venv\Scripts\Activate.ps1
python ders7.py
```

Sanal ortam açılmazsa, aynı klasörde:

```powershell
..\.venv\Scripts\python.exe ders7.py
```

Pencereler `q` veya herhangi bir tuşla kapanır. Kamera kullanan dersler web kamerasını açar. Görüntü dosyası yoksa birçok ders kendi test görüntüsünü üretir. Ders 21 ve 22 için `ultralytics`, ders 22 için `lap` gerekir. İkisi de sanal ortamda kurulu. Model dosyası `yolov8s.pt` bu klasördedir.

**EN**  
Run the commands **from this folder**, using the project virtual environment. The system `python` command can point at an install that does not have OpenCV.

```powershell
cd Goruntu_Isleme_Dersleri
..\.venv\Scripts\Activate.ps1
python ders7.py
```

If the environment does not activate, from that same folder:

```powershell
..\.venv\Scripts\python.exe ders7.py
```

Windows close with `q` or any key. Lessons that need a camera open the webcam. If an image file is missing, many lessons draw their own test image. Lessons 21 and 22 need `ultralytics`. Lesson 22 also needs `lap`. Both are installed in the virtual environment. The model file `yolov8s.pt` is in this folder.

## Sayfa açıklamaları / Page notes

### goruntu_anatomisi.py

**TR**  
Görüntünün bir sayı matrisi olduğunu gösterir. `resim/image.jpg` yüklenir. Terminalde yükseklik, genişlik, B-G-R kanal sayısı, veri tipi, toplam piksel ve bellek boyutu yazılır. Ortadaki pikselin mavi, yeşil ve kırmızı değerleri basılır. `cv2.split` üç kanalı ayırır; pano orijinal görüntünün yanında mavi, yeşil ve kırmızı kanalları gösterir.

**EN**  
Shows that an image is a matrix of numbers. It loads `resim/image.jpg`. The terminal prints height, width, B-G-R channel count, data type, total pixels, and memory size. It also prints the blue, green, and red values of the center pixel. `cv2.split` separates the three channels. The panel shows the original next to the blue, green, and red channels.

**Fonksiyonlar / Functions:** `cv2.imread`, `cv2.split`, `cv2.merge`, `cv2.imshow`

<img src="Goruntu_Isleme_Dersleri/screenshots/goruntunun_anatomisi.jpg" alt="Goruntunun anatomisi: orijinal ve BGR kanallari" width="720">

### ders1.py

**TR**  
Tek bir görüntüyü açar ve künyesini yazar. Yol `resim/image.jpg`. Dosya okunamazsa 300x400 siyah tuval üzerine turuncu dikdörtgen ve mavi daire çizilir. `shape` ile yükseklik, genişlik ve kanal sayısı terminale yazılır. Görüntü 1000x700 pencerede açılır.

**EN**  
Opens one image and prints its identity. The path is `resim/image.jpg`. If the file cannot be read, it draws an orange rectangle and a blue circle on a 300x400 black canvas. `shape` supplies height, width, and channel count. The image opens in a 1000x700 window.

**Fonksiyonlar / Functions:** `cv2.imread`, `cv2.rectangle`, `cv2.circle`, `cv2.namedWindow`, `cv2.imshow`

<img src="Goruntu_Isleme_Dersleri/screenshots/ders1.jpg" alt="Ders 1: yuklenen cicek goruntusu ve boyut ciktilari" width="720">

### ders2.py

**TR**  
İşi iki fonksiyona böler. `resim_alma()` görüntüyü yükler, boyutlarını yazar ve pencereyi açar. Pencere kapanınca `kamera_alma()` web kamerasını açar, kareyi 400x300 yapar, yatay çevirir ve `q` basılana kadar gösterir. Kamera açılmazsa fonksiyon döner.

**EN**  
Splits the work into two functions. `resim_alma()` loads the image, prints its size, and opens a window. After that window closes, `kamera_alma()` opens the webcam, resizes each frame to 400x300, flips it horizontally, and shows it until `q`. If the camera does not open, the function returns.

**Fonksiyonlar / Functions:** `cv2.imread`, `cv2.VideoCapture`, `cv2.resize`, `cv2.flip`

<img src="Goruntu_Isleme_Dersleri/screenshots/ders2.jpg" alt="Ders 2: canli kamera penceresi" width="720">

### ders3.py

**TR**  
Dört işlemi 2x2 panoda yan yana koyar: yeşil kutuyla işaretlenmiş ROI, sadece o bölgeye uygulanan Gauss bulanıklığı, 30 derece döndürme ve 2 kat dijital zoom. Zoom, ortaya yakın bölgeyi kırpıp eski boyuta büyütür. Görüntü `resim/image.jpg` dosyasıdır. Dosya yoksa ızgaralı bir test sahnesi üretilir.

**EN**  
Places four operations on a 2x2 panel: an ROI marked with a green box, Gaussian blur applied only to that region, a 30-degree rotation, and 2x digital zoom. Zoom crops the center and scales it back to the original size. The image is `resim/image.jpg`. If the file is missing, the script builds a gridded test scene.

**Fonksiyonlar / Functions:** `cv2.GaussianBlur`, `cv2.getRotationMatrix2D`, `cv2.warpAffine`, `cv2.resize`

<img src="Goruntu_Isleme_Dersleri/screenshots/ders3.jpg" alt="Ders 3: ROI, bulaniklik, dondurme ve zoom" width="720">

### ders4.py

**TR**  
Görüntü aritmetiğini ve canlı filigranı gösterir. Önce 250+20 hesabı yazılır: NumPy taşarak 14 verir, `cv2.add` 255'te doyar. Sonra kamera görüntüsünün üzerine bir şerit ve `ayse` yazısı bindirilir. `+` ve `-` filigran saydamlığını değiştirir. `w` ve `s` parlaklığı `cv2.add` ve `cv2.subtract` ile değiştirir. `k` kareyi `ciktilar/` altına kaydeder. `q` çıkar. Kamera açılmazsa `veri/video/ornek.mp4` aranır.

**EN**  
Shows image arithmetic and a live watermark. It first prints 250+20: NumPy wraps to 14, while `cv2.add` saturates at 255. A bar and the text `ayse` are then blended onto the camera. `+` and `-` change watermark opacity. `w` and `s` change brightness with `cv2.add` and `cv2.subtract`. `k` saves the frame under `ciktilar/`. `q` quits. If the camera does not open, the script looks for `veri/video/ornek.mp4`.

**Fonksiyonlar / Functions:** `cv2.add`, `cv2.subtract`, `cv2.addWeighted`, `cv2.VideoCapture`

<img src="Goruntu_Isleme_Dersleri/screenshots/ders4.jpg" alt="Ders 4: canli filigran" width="720">

### ders5.py

**TR**  
Kameradan yaklaşık 10 saniyelik işlenmiş video kaydeder. Her kare griye çevrilir, bulanıklaştırılır, Canny kenarları yeşil kanala yazılır ve orijinale `cv2.addWeighted` ile eklenir. Çıktı `ciktilar/islenmis_video.mp4` dosyasıdır. `q` kaydı erken bitirir. Terminalde ilerleme çubuğu ve dosya boyutu yazılır. Kamera yoksa `veri/video/ornek.mp4` denenir.

**EN**  
Records about 10 seconds of processed video from the camera. Each frame is converted to gray, blurred, and given Canny edges in the green channel. Those edges are blended back with `cv2.addWeighted`. The file is `ciktilar/islenmis_video.mp4`. `q` stops the recording early. The terminal prints a progress bar and the file size. If there is no camera, it tries `veri/video/ornek.mp4`.

**Fonksiyonlar / Functions:** `cv2.Canny`, `cv2.VideoWriter`, `cv2.addWeighted`

<img src="Goruntu_Isleme_Dersleri/screenshots/ders5.jpg" alt="Ders 5: kenar eklenmis video kaydi" width="720">

### ders6.py

**TR**  
Histogramla poz teşhisi yapar. `histogram_ciz` gri görüntünün 256 kutulu histogramını çizer. `histogram_yorumla` ortalama ve standart sapmaya bakıp karanlık, parlak, düşük kontrast veya iyi pozlanmış der. `ornek_uret` bu dört örneği üretir. Pencere üstte görüntüyü, altta histogramı gösterir. Aynı üç fonksiyon ders 7 ve ders 8 tarafından da kullanılır.

**EN**  
Diagnoses exposure with a histogram. `histogram_ciz` draws the 256-bin histogram of a gray image. `histogram_yorumla` uses the mean and standard deviation to call the image dark, bright, low-contrast, or well exposed. `ornek_uret` builds those four samples. The window shows the image on top and the histogram below. Lessons 7 and 8 reuse these three functions.

**Fonksiyonlar / Functions:** `cv2.calcHist`, `cv2.normalize`, `cv2.convertScaleAbs`

<img src="Goruntu_Isleme_Dersleri/screenshots/ders6.jpg" alt="Ders 6: dort ornek ve histogramlari" width="720">

### ders7.py

**TR**  
Kontrast düzeltmenin üç yolunu karşılaştırır: germe (`cv2.normalize` ile 0–255), histogram eşitleme (`cv2.equalizeHist`) ve CLAHE (`cv2.createCLAHE`). Deney A düzgün ışıkta düşük kontrasttır; germe yeter. Deney B dengesiz ışık ve parlak bir yansımadır. Germe neredeyse değişmez, global eşitleme bir tarafı yakar, CLAHE yerel kontrastı yükseltir. Son panel renkli görüntüde yanlış yolu ve doğru yolu yan yana koyar. B, G ve R kanallarını ayrı eşitlemek renkleri bozar. Doğru yol LAB uzayında yalnız L kanalına CLAHE uygulamaktır. Histogram çizimi `ders6.py` içinden gelir. Üç pencere art arda açılır. Her birini bir tuşla kapatın.

**EN**  
Compares three ways to fix contrast: stretching with `cv2.normalize` to 0–255, histogram equalization with `cv2.equalizeHist`, and CLAHE with `cv2.createCLAHE`. Experiment A is even light and low contrast, so stretching is enough. Experiment B has uneven light and a bright reflection. Stretching barely changes it, global equalization burns one side, and CLAHE raises local contrast. The last panel compares the wrong and right paths on a color image. Equalizing B, G, and R separately ruins the colors. The right path applies CLAHE only to the L channel in LAB space. The histogram drawing comes from `ders6.py`. Three windows open one after another. Close each with any key.

**Fonksiyonlar / Functions:** `cv2.normalize`, `cv2.equalizeHist`, `cv2.createCLAHE`, `cv2.cvtColor`

**Çalıştırma / Run:** `python ders7.py`

<img src="Goruntu_Isleme_Dersleri/screenshots/ders7-1.jpg" alt="Ders 7 deney A: dusuk kontrastta germe, esitleme ve CLAHE" width="720">

<img src="Goruntu_Isleme_Dersleri/screenshots/ders7-2.jpg" alt="Ders 7 deney B: dengesiz isikta germe, esitleme ve CLAHE" width="720">

<img src="Goruntu_Isleme_Dersleri/screenshots/ders7-3.jpg" alt="Ders 7: BGR esitleme ile LAB CLAHE karsilastirmasi" width="720">

### ders8.py

**TR**  
Ders 7'deki kipleri canlı görüntüde çalıştırır. Solda gri kare ve teşhis yazısı, sağda o karenin histogramı vardır. Tuşlar: `o` orijinal, `g` germe, `e` eşitleme, `c` CLAHE, `q` çıkış. Teşhis metni `ders6.histogram_yorumla` ile üretilir. Kamera açılmazsa sırayla `veri/video/ornek.mp4`, `video/video1.mp4`, `video/video2.mp4` ve `video/video3.mp4` denenir.

**EN**  
Runs the lesson 7 modes on a live image. The left side is the gray frame and the diagnosis. The right side is that frame's histogram. Keys: `o` original, `g` stretch, `e` equalize, `c` CLAHE, `q` quit. The diagnosis text comes from `ders6.histogram_yorumla`. If the camera does not open, the script tries `veri/video/ornek.mp4`, then `video/video1.mp4`, `video/video2.mp4`, and `video/video3.mp4`.

**Fonksiyonlar / Functions:** `cv2.VideoCapture`, `cv2.equalizeHist`, `cv2.createCLAHE`, `cv2.calcHist`

**Çalıştırma / Run:** `python ders8.py`

<img src="Goruntu_Isleme_Dersleri/screenshots/ders8.jpg" alt="Ders 8: canli histogram, orijinal kip" width="720">

### ders9.py

**TR**  
İki gürültü türünde filtre yarışı yapar. Gaussian gürültüde ortalama, Gauss ve medyan filtreleri PSNR ile kıyaslanır. Tuz-biber gürültüsünde medyan kazanır. Ortalama filtre siyah-beyaz noktaları gri lekeye yayar. Örnek resim `veri/resim/ornek.jpg` yoksa şekillerden bir test görüntüsü üretilir. İki pencere sırayla açılır.

**EN**  
Races filters on two kinds of noise. On Gaussian noise it compares average, Gaussian, and median filters with PSNR. On salt-and-pepper noise the median filter wins. The average filter spreads black and white pixels into gray spots. If `veri/resim/ornek.jpg` is missing, the script draws a test image from shapes. Two windows open in sequence.

**Fonksiyonlar / Functions:** `cv2.GaussianBlur`, `cv2.medianBlur`, `cv2.blur`

<img src="Goruntu_Isleme_Dersleri/screenshots/ders9.jpg" alt="Ders 9: gurultu ve filtre karsilastirmasi" width="720">

### ders10.py

**TR**  
Canlı gürültü temizleme. Kamera üç sütunda gösterilir: orijinal, filtre sonucu ve filtrenin sildiği fark. Tuşlar: `1` filtresiz, `2` ortalama, `3` Gauss, `4` medyan, `5` bilateral, `+` ve `-` çekirdek boyutu, `q` çıkış. Laplacian varyansı keskinlik olarak yazılır. Anlık FPS de ekrandadır. Yedek video yolu `veri/video/ornek.mp4`.

**EN**  
Live noise cleaning. The camera is shown in three columns: original, filtered result, and the difference the filter removed. Keys: `1` no filter, `2` average, `3` Gaussian, `4` median, `5` bilateral, `+` and `-` kernel size, `q` quit. Laplacian variance is printed as sharpness. Instant FPS is on screen too. The backup video path is `veri/video/ornek.mp4`.

**Fonksiyonlar / Functions:** `cv2.blur`, `cv2.GaussianBlur`, `cv2.medianBlur`, `cv2.bilateralFilter`, `cv2.Laplacian`

<img src="Goruntu_Isleme_Dersleri/screenshots/ders10-1.jpg" alt="Ders 10 ekran 1: canli filtre paneli" width="720">

<img src="Goruntu_Isleme_Dersleri/screenshots/ders10-2.jpg" alt="Ders 10 ekran 2: canli filtre paneli" width="720">

<img src="Goruntu_Isleme_Dersleri/screenshots/ders10-3.jpg" alt="Ders 10 ekran 3: canli filtre paneli" width="720">

<img src="Goruntu_Isleme_Dersleri/screenshots/ders10-4.jpg" alt="Ders 10 ekran 4: canli filtre paneli" width="720">

### ders11.py

**TR**  
Kenar bulmadan önce bulanıklaştırmanın nedenini gösterir. Aynı Canny eşikleriyle gürültülü görüntü kirli kenar, Gauss sonrası görüntü temiz kenar verir. İkinci pencerede Sobel X dikey kenarları, Sobel Y yatay kenarları, büyüklük ikisinin birleşimini gösterir. Üçüncü pencerede dört Canny eşik çifti karşılaştırılır. Eşik yükseldikçe zayıf kenarlar kaybolur. Örnek resim yoksa gürültülü bir test görüntüsü çizilir.

**EN**  
Shows why blur comes before edge detection. With the same Canny thresholds, the noisy image gives dirty edges and the Gaussian-blurred image gives clean edges. The second window shows Sobel X for vertical edges, Sobel Y for horizontal edges, and the magnitude of both. The third window compares four Canny threshold pairs. Higher thresholds drop the weak edges. If the sample image is missing, the script draws a noisy test image.

**Fonksiyonlar / Functions:** `cv2.Canny`, `cv2.Sobel`, `cv2.GaussianBlur`

<img src="Goruntu_Isleme_Dersleri/screenshots/ders11-1.jpg" alt="Ders 11: bulaniklastirma oncesi ve sonrasi Canny" width="720">

<img src="Goruntu_Isleme_Dersleri/screenshots/ders11-2.jpg" alt="Ders 11: Sobel X, Sobel Y ve buyukluk" width="720">

<img src="Goruntu_Isleme_Dersleri/screenshots/ders11-3.jpg" alt="Ders 11: Canny esik karsilastirmasi" width="720">

### ders12.py

**TR**  
Eşikleme yöntemlerini canlı karşılaştırır. Dört panel vardır: orijinal, sabit eşik, Otsu ve adaptif eşik. Otsu eşik değerini kendisi seçer. Tuşlar: `w` ve `s` sabit eşik, `e` ve `d` blok boyutu, `r` ve `f` C sabiti, `m` Gaussian ile mean arasında geçiş, `q` çıkış. Yandan aydınlatılmış bir kâğıtta adaptif eşik, sabit eşikten daha düzgün kalır. Yedek video `veri/video/ornek.mp4`.

**EN**  
Compares thresholding methods live. The four panels are original, fixed threshold, Otsu, and adaptive threshold. Otsu chooses its own threshold. Keys: `w` and `s` change the fixed threshold, `e` and `d` change block size, `r` and `f` change the C constant, `m` switches Gaussian and mean, `q` quits. On a page lit from the side, adaptive threshold stays more even than a fixed threshold. The backup video is `veri/video/ornek.mp4`.

**Fonksiyonlar / Functions:** `cv2.threshold`, `cv2.THRESH_OTSU`, `cv2.adaptiveThreshold`

<img src="Goruntu_Isleme_Dersleri/screenshots/ders12.jpg" alt="Ders 12: sabit, Otsu ve adaptif esik" width="720">

### ders13.py

**TR**  
Morfolojiyi bozuk bir maske üzerinde sayıyla anlatır. Maskede lekeler, delikler ve bir çatlak vardır. Aşınma lekeleri siler ama delikleri büyütür. Genişleme delikleri kapatır ama lekeleri büyütür. Açma, önce aşınma sonra genişlemedir ve dış lekeleri temizler. Kapama, önce genişleme sonra aşınmadır ve iç delikleri doldurur. İkisi art arda uygulanınca hedef 1 parça ve 0 delik olur. Parça ve delik sayıları konturlarla sayılır.

**EN**  
Explains morphology with counts on a broken mask. The mask has specks, holes, and a crack. Erosion removes specks but grows holes. Dilation closes holes but grows specks. Opening is erosion followed by dilation, and it clears outside specks. Closing is dilation followed by erosion, and it fills inside holes. Used one after the other, the target is 1 piece and 0 holes. Piece and hole counts come from contours.

**Fonksiyonlar / Functions:** `cv2.erode`, `cv2.dilate`, `cv2.morphologyEx`, `cv2.findContours`

<img src="Goruntu_Isleme_Dersleri/screenshots/ders13.jpg" alt="Ders 13: asinma, genisleme, acma ve kapama" width="720">

### ders14.py

**TR**  
Renk maskesini morfolojiyle birleştirir. Kamera BGR'den HSV'ye çevrilir. Kaydırıcılar H, S, V alt ve üst sınırlarını ve çekirdek boyutunu değiştirir. `p` görüntünün ortasındaki renkten aralık öğrenir. Kırmızı, renk çemberinde iki aralığa bölünür. `m` morfolojiyi açıp kapatır. Dört panel: kamera, ham `inRange` maskesi, açma ve kapama sonrası maske, maskenin orijinale uygulanmış hali. Yedek video `veri/video/ornek.mp4`.

**EN**  
Combines a color mask with morphology. The camera is converted from BGR to HSV. Trackbars change the lower and upper H, S, and V limits and the kernel size. `p` learns the range from the color at the center of the image. Red is split into two ranges on the hue circle. `m` turns morphology on and off. Four panels: camera, raw `inRange` mask, mask after opening and closing, and that mask applied to the original. The backup video is `veri/video/ornek.mp4`.

**Fonksiyonlar / Functions:** `cv2.cvtColor`, `cv2.inRange`, `cv2.morphologyEx`, `cv2.createTrackbar`

<img src="Goruntu_Isleme_Dersleri/screenshots/ders14.jpg" alt="Ders 14: HSV renk maskesi ve morfoloji" width="720">

### ders15.py

**TR**  
Kontur, sınırlayıcı kutu ve ağırlık merkezi. Görüntü eşiklenir, açma ve kapama uygulanır, dış konturlar bulunur. Alanı eşiğin altındaki konturlar atılır. Kalan her nesneye dikdörtgen, merkez noktası ve en/boy oranı çizilir. Terminal, eşik 0 iken gürültünün de nesne sayıldığını ve eşik çok yüksekken gerçek nesnelerin elendiğini gösterir. Örnek resim yoksa renkli şekillerden bir sahne üretilir.

**EN**  
Contours, bounding boxes, and centroids. The image is thresholded, opened and closed, and the outer contours are found. Contours below the area limit are dropped. Each remaining object gets a rectangle, a center point, and an aspect ratio. The terminal shows that a limit of 0 counts noise as objects, and a limit that is too high drops real objects. If the sample image is missing, the script builds a scene from colored shapes.

**Fonksiyonlar / Functions:** `cv2.findContours`, `cv2.boundingRect`, `cv2.contourArea`, `cv2.moments`

<img src="Goruntu_Isleme_Dersleri/screenshots/ders15.jpg" alt="Ders 15: kontur, kutu ve merkez" width="720">

### ders16.py

**TR**  
Merkez takibi ve çizgi sayacı. `MerkezIzleyici` her kutuyu bir önceki karedeki en yakın merkeze bağlar, kimliği sabit tutar ve bir süre kaybolan kimliği siler. `CizgiSayaci` sarı çizgiyi yukarıdan aşağı veya aşağıdan yukarı geçen nesneleri sayar. Arkada kısa bir yörünge çizilir. Argüman verilmezse hareketli yapay sahne kullanılır. Kamera veya video yolu `calistir` fonksiyonuna verilebilir. `q` çıkar. Pencerenin köşesinde tespit maskesi vardır.

**EN**  
Centroid tracking and a line counter. `MerkezIzleyici` links each box to the nearest center from the previous frame, keeps the identity stable, and deletes an identity that stays missing. `CizgiSayaci` counts objects that cross the yellow line downward or upward. A short trail is drawn behind each object. With no argument, a moving synthetic scene is used. A camera or video path can be passed to `calistir`. `q` quits. A detection mask sits in the corner of the window.

**Fonksiyonlar / Functions:** `cv2.findContours`, `cv2.boundingRect`, merkez eşleme / centroid matching

<img src="Goruntu_Isleme_Dersleri/screenshots/ders16.jpg" alt="Ders 16: kimlik takibi ve sayim cizgisi" width="720">

### ders17.py

**TR**  
Atölye arayüz iskeleti. `customtkinter` ile koyu bir pencere açılır. Kamera veya dosyadan video, oynat ve durdur, güven eşiği, yeşil ve kırmızı çokgen bölgeler, ekran görüntüsü, video kaydı ve altta bir rapor kutusu vardır. Her kare bulanıklaştırılır, eşiklenir, açma ve kapama uygulanır, konturlar kutulanır. Merkez hangi çokgenin içindeyse kutu o renge boyanır. Kayıtlar `ciktilar/` altına yazılır.

**EN**  
Workshop interface skeleton. `customtkinter` opens a dark window with camera or file video, play and pause, a confidence threshold, green and red polygon regions, a screenshot button, video recording, and a report box at the bottom. Each frame is blurred, thresholded, opened and closed, and its contours are boxed. The box color follows the polygon that contains the center. Recordings are written under `ciktilar/`.

**Fonksiyonlar / Functions:** `cv2.threshold`, `cv2.findContours`, `cv2.pointPolygonTest`, `cv2.VideoWriter`  
**Ek kütüphane / Extra library:** `customtkinter`, `pillow`

<img src="Goruntu_Isleme_Dersleri/screenshots/ders17.jpg" alt="Ders 17: atölye arayuzu" width="720">

### ders18.py

**TR**  
Yüz ve plaka bölgesini maskeler. Yüz için `haarcascade_frontalface_default.xml` kullanılır. Plaka adayları kenar ve en/boy oranıyla bulunur. Üç yöntem vardır: bulanıklaştırma, mozaik, düz renk ile kapatma. Açılışta menü sorar: `1` canlı kamera, `2` dosyadan resim, `3` yapay bir plaka sahnesinde üç yöntemin karşılaştırması. `q` videoyu kapatır.

**EN**  
Masks faces and license-plate regions. Faces use `haarcascade_frontalface_default.xml`. Plate candidates are found from edges and aspect ratio. The three methods are blur, pixelation, and a flat color cover. The menu at startup asks: `1` live camera, `2` an image from disk, `3` a comparison of the three methods on a synthetic plate scene. `q` closes the video.

**Fonksiyonlar / Functions:** `cv2.CascadeClassifier`, `cv2.GaussianBlur`, `cv2.resize`

<img src="Goruntu_Isleme_Dersleri/screenshots/ders18.jpg" alt="Ders 18: yuz ve plaka maskeleme" width="720">

### ders19.py

**TR**  
Su üstü hedef tespiti. Görüntü LAB uzayında CLAHE ile dengelenir. Alt şeritten suyun HSV aralığı öğrenilir. Su rengi olmayan ve ufuk çizgisinin altındaki bölgeler hedef adayı olur. İkinci kip arka plan çıkarımıyla hareket maskesi üretir. Üçüncü kip renk ve hareket maskesinin kesişimini alır. Konturlar alan ve en/boy ile elenir. Kaynak verilmezse dalgalı yapay bir deniz sahnesi üretilir. Tuşlar: `1` renk, `2` hareket, `3` kesişim, `o` rengi yeniden öğren, `u` ve `j` ufuk çizgisi, `q` çıkış.

**EN**  
Detects targets on the water surface. The image is balanced with CLAHE in LAB space. The water HSV range is learned from the lower strip. Regions that are not water-colored and sit below the horizon become target candidates. The second mode builds a motion mask with background subtraction. The third mode takes the intersection of the color and motion masks. Contours are filtered by area and aspect ratio. With no source, a wavy synthetic sea scene is generated. Keys: `1` color, `2` motion, `3` intersection, `o` relearn the color, `u` and `j` move the horizon, `q` quit.

**Fonksiyonlar / Functions:** `cv2.createCLAHE`, `cv2.inRange`, `cv2.createBackgroundSubtractorMOG2`, `cv2.findContours`

<img src="Goruntu_Isleme_Dersleri/screenshots/ders19.jpg" alt="Ders 19: su ustu hedef maskesi" width="720">

### ders20.py

**TR**  
Otonom karar desteği. Ders 19'daki renk maskesine merkez takibi, hız tahmini, yasak bölge ve bir komut üreteci eklenir. Ekranda sapma, hız, mesafe ve alarm vardır. Her 30 karede bir telemetri satırı tutulur. Çıkışta `ciktilar/telemetri.json` yazılır. Kaynak verilmezse yapay deniz sahnesi kullanılır.

**EN**  
Autonomous decision support. It adds centroid tracking, speed estimation, a forbidden zone, and a command generator on top of the lesson 19 color mask. The screen shows offset, speed, distance, and an alarm. A telemetry row is stored every 30 frames. On exit it writes `ciktilar/telemetri.json`. With no source, the synthetic sea scene is used.

**Fonksiyonlar / Functions:** `cv2.inRange`, `cv2.findContours`, merkez takibi / centroid tracking, JSON kayıt / JSON log

<img src="Goruntu_Isleme_Dersleri/screenshots/ders20.jpg" alt="Ders 20: karar destek ekrani" width="720">

### ders21.py

**TR**  
YOLOv8 ile nesne tespiti. `yolov8s.pt` yüklenir. Menü: `1` canlı kamera, `2` resim üzerinde güven eşiği deneyi ve `yolov8n` ile `yolov8s` kıyaslaması, `3` dosyadan video. Trafik sınıfları ayrı renklerle çizilir: yaya, bisiklet, otomobil, motosiklet, otobüs, kamyon, trafik lambası, dur tabelası. Canlı modda `+` ve `-` güven eşiğini değiştirir. `t` yalnız trafik sınıfları ile tüm sınıflar arasında geçer. `q` çıkar.

**EN**  
Object detection with YOLOv8. It loads `yolov8s.pt`. The menu is: `1` live camera, `2` a confidence-threshold experiment on an image plus a `yolov8n` versus `yolov8s` comparison, `3` a video from disk. Traffic classes are drawn in separate colors: person, bicycle, car, motorcycle, bus, truck, traffic light, stop sign. In live mode, `+` and `-` change the confidence threshold. `t` switches between traffic classes only and all classes. `q` quits.

**Fonksiyonlar / Functions:** `ultralytics.YOLO`, `model.predict`

**Çalıştırma / Run:** `python ders21.py`, sonra / then `1`, `2`, or `3`.

<img src="Goruntu_Isleme_Dersleri/screenshots/ders21.jpg" alt="Ders 21: YOLOv8 tespit" width="720">

### ders22.py

**TR**  
YOLOv8 takibi ile şerit bazlı trafik analizi. Yalnız otomobil, motosiklet, otobüs ve kamyon izlenir (`classes` 2, 3, 5, 7). `model.track` ve ByteTrack her araca kimlik verir. Sol ve sağ şerit çokgenlerinin içindeki araçlar sayılır. Yoğunluk akıcı, orta veya yoğun olarak etiketlenir. Her aracın son konumlarından kısa bir iz çizilir. Tuşlar: `a` ve `z` kaç karede bir çıkarım yapılacağı, `+` ve `-` güven eşiği, `q` çıkış. Çıkışta şerit toplamları yazılır ve `ciktilar/trafik_analizi.json` kaydedilir. Kaynak sırası `veri/video/trafik.mp4`, sonra `video/video1.mp4`, `video/video2.mp4`, `video/video3.mp4`. Hiçbiri yoksa kamera açılır. `lap` paketi ByteTrack için zorunludur.

**EN**  
Lane-based traffic analysis with YOLOv8 tracking. Only car, motorcycle, bus, and truck are tracked (`classes` 2, 3, 5, 7). `model.track` and ByteTrack give each vehicle an identity. Vehicles inside the left and right lane polygons are counted. Density is labeled flowing, medium, or heavy. A short trail is drawn from each vehicle's recent positions. Keys: `a` and `z` change how many frames to skip between inferences, `+` and `-` change the confidence threshold, `q` quits. On exit the lane totals are printed and `ciktilar/trafik_analizi.json` is saved. The source order is `veri/video/trafik.mp4`, then `video/video1.mp4`, `video/video2.mp4`, and `video/video3.mp4`. If none of those exist, the camera opens. The `lap` package is required for ByteTrack.

**Fonksiyonlar / Functions:** `YOLO.track`, `cv2.pointPolygonTest`, `cv2.polylines`

**Çalıştırma / Run:** `python ders22.py`

<img src="Goruntu_Isleme_Dersleri/screenshots/ders22.jpg" alt="Ders 22: serit bazli arac takibi" width="720">

## Klasörler / Folders

| Klasör / Folder | TR | EN |
| --- | --- | --- |
| `resim/` | `image.jpg` ve `car.jpg`. Birçok ders bunları okur. | `image.jpg` and `car.jpg`. Many lessons read these. |
| `video/` | `video2.mp4`, `video3.mp4`. Ders 22 ilk bulduğunu kullanır. | `video2.mp4`, `video3.mp4`. Lesson 22 uses the first one it finds. |
| `screenshots/` | Yukarıda derslerin altında gösterilen ekran görüntüleri. | The screenshots shown under each lesson above. |
| `ciktilar/` | Scriptlerin yazdığı video, fotoğraf ve JSON. | Video, photos, and JSON written by the scripts. |
| `haarcascade_frontalface_default.xml` | Ders 18 yüz modeli. | Lesson 18 face model. |
| `yolov8s.pt` | Ders 21 ve 22 YOLO modeli. | YOLO model for lessons 21 and 22. |

## Bağımlılıklar / Dependencies

Installed in the virtual environment: `opencv-python`, `numpy`, `ultralytics`, `lap`, `customtkinter`, `pillow`.
