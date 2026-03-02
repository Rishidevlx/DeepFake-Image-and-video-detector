# 🚀 Namma Deepfake Detector Project - A-Z Simple Explanation 

Vanakam! Indha project eppadi work aaguthu, idhula enna enna tech use pannirukkom nu AI pathi edhuvume theriyathavangalukku kooda puriyura mathiri simple ah explain panni irukken.

---

## 1. Frontend (Namakku Kannaala Theriyura Website)
**Technologies Used:** `HTML`, `CSS`, `JavaScript` (No expensive frameworks)

* **UI Design:** Oru professional / cybersecurity hacker dashboard mathiri namma website ah design pannirukkom. 
* **Enna nadakkum?:** User oru image-oh illa video-vayo ulla drag and drop pannalam. Upload panna udane poyi "Analyze" button ah amukkuna, andha media file suthama namma Backend (Moolai) ku anuppapadum. 
* **Animations:** Progress rings, floating cards nu ellame neon green color la Cyberpunk style la CSS vachu uruvakkirukkom.

---

## 2. Backend (Main Server / Namma Project oda Engine)
**Technologies Used:** `Python`, `Flask`

* **Flask Endraal Enna?:** Namma UI (Website) yum AI (Brain) yum inaikkura oru paalam dhaan indha Flask.
* User anuppura image-oh / video-vo muthalla inga dhaan varum. Flask adha vaangi, adhu image-a illa video-va nu check pannum.

---

## 3. Video & Image Processing (Media-va Epdi Kaiyalrom?)
**Technologies Used:** `OpenCV` (Computer Vision Library)

* **Image na:** Direct ah OpenCV vachu read panni adutha step ku anuppidum.
* **Video na:** Video-va appadiye AI kitta thara mudiyathu (PC hang aagidum). Adhunaala `video_process.py` nu oru script ezhudhi, andha video-la irundhu correct ah oru 25 frames (photos) ah mattum cut panni edukkom. Andha ovvoru frame-um thani thaniya analysis ku pogum.

---

## 4. Face Detection (Mugatha Mattum Thedi Kandupidippadhu)
**Technologies Used:** `OpenCV Haar Cascades`

* Deepfake na max face ah dhaan maathuvanga (background ah illa).
* Adhunaala namma `face_detect.py` la Haar Cascades (Face kandupidikira old but fast algorithm) use panni, andha full photo-la enga mugam irukku nu kandupudichu adha mattum chinna pettiya (crop panni) vettikuvom. 
* Indha vettuna mugam dhaan AI kitta padikka poguthu!

---

## 5. Algorithmic Forensic Checks (Thedi Pidikira Tech)
Indhu namma first filter. AI ta porathukku munnadi chinna chinna mathematical velaigal idhu paakum.
* **Noise Analysis:** Image la ethachum satham (pixels disturbance) irukka nu pakum.
* **Compression / Blur:** Deepfake create pannavanga edit pandrapo, photo blur aagidum illa quality koranjidum. Adha kandupudikkum.
* Idhellam combine panni oru **Forensic Score (30%)** uruvakkum.

---

## 6. Dataset (Model Padikka Thevaiana Puththagangal)
Namma AI-ku namma dhaan Real edhu, Fake edhu nu sollikudukanum. Adhukku peru dhaan Dataset.
* **Fake Dataset (300 Images):** `download_fake_faces.py` nu oru network script ezhudhi, `thispersondoesnotexist.com` (AI produce pandra fake mugangal) nu oru site la irundhu auto-download panni `dataset/fake/` folder la vecchom.
* **Real Dataset (300 Images):** Kaggle (Data Scientist-gal koodum idam) la irundhu real aana 300 manushangaloda mugatha download panni `dataset/real/` folder la vecchom.

---

## 7. The AI Brain: CNN Model (Namma AI Engine)
**Technologies Used:** `TensorFlow`, `Keras`

* **CNN (Convolutional Neural Network) na enna?:** Oru computer eppadi kannaala paarthu purinjikuthu nu pandra AI technology idhu. 
* **Train Training (`train_model.py`):** Namma `tensorFlow` use panni andha 600 images-ayum 96x96 pixels-ku chinadhakki, namma Model kitta thandom. 
* Namma Model adha 6 thadava thirumba thirumba paarthu (Epochs = 6) padichu, 99.7% Accuracy oda "Real enna, Fake enna" nu kathukichu.
* Kathukittadha `cnn_model.h5` nu oru puththagam mathiri (weights file) namma PC la save panni vachukkum.

---

## 8. Final Decision Fusion (Mudivu Edukkum Neram)
Oru puthu photo upload aagumbodhu:
1. **CNN Score (70% Power):** Namma AI Brain photo-va paarthu oru score tharum. 
2. **Forensic Score (30% Power):** Namma mathematical checks oru score tharum.

Rendaiyum kalandhu oru **Final Threat Level Score** a URUVAkki namma Dashboard la semmaya show pannitom!

Idhuthaan namma project oda A-Z secret! 🔥
