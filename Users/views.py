import shutil
from django.shortcuts import render
from sklearn.model_selection import train_test_split

from Real_time_Weapon_Detection import settings

# from Real_time_Weapon_Detection.settings import MEDIA_ROOT, MEDIA_URL




from .models import userRegisteredTable
from django.core.exceptions import ValidationError
from django.contrib import messages


def userRegisterCheck(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        username = request.POST.get("loginId")
        mobile = request.POST.get("mobile")
        password = request.POST.get("password")
        

        # Create an instance of the model
        user = userRegisteredTable(
            name=name,
            email=email,
            loginid=username,
            mobile=mobile,
            password=password,
            
        )

        try:
            # Validate using model field validators
            user.full_clean()
            
            # Save to DB
            user.save()
            messages.success(request,'registration Successfully done,please wait for admin APPROVAL')
            return render(request, "userRegisterForm.html")


        except ValidationError as ve:
            # Get a list of error messages to display
            error_messages = []
            for field, errors in ve.message_dict.items():
                for error in errors:
                    error_messages.append(f"{field.capitalize()}: {error}")
            return render(request, "userRegisterForm.html", {"messages": error_messages})

        except Exception as e:
            # Handle other exceptions (like unique constraint fails)
            return render(request, "userRegisterForm.html", {"messages": [str(e)]})

    return render(request, "userRegisterForm.html")


def userLoginCheck(request):
    if request.method=='POST':
        username=request.POST['userUsername']
        password=request.POST['userPassword']

        try:
            user=userRegisteredTable.objects.get(loginid=username,password=password)

            if user.status=='Active':
                request.session['id']=user.id
                request.session['name']=user.name
                request.session['email']=user.email
                
                return render(request,'users/userHome.html')
            else:
                messages.error(request,'Status not activated please wait for admin approval')
                return render(request,'userLoginForm.html')
        except:
            messages.error(request,'Invalid details please enter details carefully or Please Register')
            return render(request,'userLoginForm.html')
    return render(request,'userLoginForm.html')


def userHome(request):
    if not request.session.get('id'):
        return render(request,'userLoginForm.html')
    return render(request,'users/userHome.html')

from django.shortcuts import render
import os
import cv2
import json
import numpy as np
import pandas as pd
import tensorflow as tf

from tensorflow.keras.applications import ResNet50
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D, Dropout, BatchNormalization
from tensorflow.keras.models import Model
from tensorflow.keras.optimizers import Adam
from tensorflow.keras.callbacks import CSVLogger, ModelCheckpoint

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report
)
from sklearn.utils.class_weight import compute_class_weight


def training(request):
    if not request.session.get("id"):
        return render(request, "userLoginForm.html")

    # # ================= PATHS =================
    # TRAIN_IMG_DIR = "media/train/images"
    # VAL_IMG_DIR = "media/val/images"

    # MODEL_PATH = "media/resnet50_model.keras"
    # LABEL_JSON_PATH = "media/class_labels.json"
    # METRICS_PATH = "media/metrics.csv"

    # IMG_SIZE = 224
    # EPOCHS = 25
    # BATCH_SIZE = 16

    # # ================= CLASS DISCOVERY FROM IMAGE NAMES =================
    # def get_classes_from_images(image_dirs):
    #     classes = set()
    #     for img_dir in image_dirs:
    #         for file in os.listdir(img_dir):
    #             if file.lower().endswith((".jpg", ".png", ".jpeg")):
    #                 class_name = file.split("_")[0]
    #                 classes.add(class_name)
    #     return sorted(list(classes))

    # class_names = get_classes_from_images([TRAIN_IMG_DIR, VAL_IMG_DIR])
    # NUM_CLASSES = len(class_names)

    # class_to_id = {name: idx for idx, name in enumerate(class_names)}
    # id_to_class = {idx: name for name, idx in class_to_id.items()}

    # # Save class labels JSON
    # with open(LABEL_JSON_PATH, "w") as f:
    #     json.dump(
    #         {
    #             "num_classes": NUM_CLASSES,
    #             "class_to_id": class_to_id,
    #             "id_to_class": id_to_class
    #         },
    #         f,
    #         indent=4
    #     )

    # # ================= LOAD DATA =================
    # def load_data(img_dir):
    #     images, labels = [], []

    #     for file in os.listdir(img_dir):
    #         if file.lower().endswith((".jpg", ".png", ".jpeg")):
    #             img_path = os.path.join(img_dir, file)

    #             img = cv2.imread(img_path)
    #             img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
    #             img = img / 255.0

    #             class_name = file.split("_")[0]
    #             label = class_to_id[class_name]

    #             images.append(img)
    #             labels.append(label)

    #     return np.array(images), np.array(labels)

    # X_train, y_train = load_data(TRAIN_IMG_DIR)
    # X_val, y_val = load_data(VAL_IMG_DIR)

    # y_train_cat = tf.keras.utils.to_categorical(y_train, NUM_CLASSES)
    # y_val_cat = tf.keras.utils.to_categorical(y_val, NUM_CLASSES)

    # # ================= CLASS WEIGHTS =================
    # class_weights = compute_class_weight(
    #     class_weight="balanced",
    #     classes=np.unique(y_train),
    #     y=y_train
    # )
    # class_weights = dict(enumerate(class_weights))

    # # ================= RESNET50 =================
    # base_model = ResNet50(
    #     weights="imagenet",
    #     include_top=False,
    #     input_shape=(224, 224, 3)
    # )

    # for layer in base_model.layers[:-30]:
    #     layer.trainable = False
    # for layer in base_model.layers[-30:]:
    #     layer.trainable = True

    # x = base_model.output
    # x = GlobalAveragePooling2D()(x)
    # x = Dense(512, activation="relu")(x)
    # x = BatchNormalization()(x)
    # x = Dropout(0.5)(x)
    # x = Dense(256, activation="relu")(x)
    # outputs = Dense(NUM_CLASSES, activation="softmax")(x)

    # model = Model(inputs=base_model.input, outputs=outputs)

    # model.compile(
    #     optimizer=Adam(learning_rate=1e-4),
    #     loss="categorical_crossentropy",
    #     metrics=["accuracy"]
    # )

    # # ================= TRAIN =================
    # model.fit(
    #     X_train,
    #     y_train_cat,
    #     validation_data=(X_val, y_val_cat),
    #     epochs=EPOCHS,
    #     batch_size=BATCH_SIZE,
    #     class_weight=class_weights,
    #     callbacks=[
    #         CSVLogger("media/training_log.csv"),
    #         ModelCheckpoint(MODEL_PATH, monitor="val_accuracy", save_best_only=True)
    #     ],
    #     verbose=1
    # )

    # # ================= METRICS =================
    # y_pred = np.argmax(model.predict(X_val), axis=1)

    # metrics_summary = {
    #     "accuracy": accuracy_score(y_val, y_pred),
    #     "precision_macro": precision_score(y_val, y_pred, average="macro", zero_division=0),
    #     "precision_micro": precision_score(y_val, y_pred, average="micro", zero_division=0),
    #     "precision_weighted": precision_score(y_val, y_pred, average="weighted", zero_division=0),
    #     "recall_macro": recall_score(y_val, y_pred, average="macro", zero_division=0),
    #     "recall_micro": recall_score(y_val, y_pred, average="micro", zero_division=0),
    #     "recall_weighted": recall_score(y_val, y_pred, average="weighted", zero_division=0),
    #     "f1_macro": f1_score(y_val, y_pred, average="macro", zero_division=0),
    #     "f1_micro": f1_score(y_val, y_pred, average="micro", zero_division=0),
    #     "f1_weighted": f1_score(y_val, y_pred, average="weighted", zero_division=0),
    # }

    # report = classification_report(
    #     y_val,
    #     y_pred,
    #     labels=list(range(NUM_CLASSES)),
    #     target_names=class_names,
    #     output_dict=True,
    #     zero_division=0
    # )

    # df_summary = pd.DataFrame([metrics_summary])
    # df_report = pd.DataFrame(report).transpose()

    # final_df = pd.concat([df_summary, df_report], axis=0)
    # final_df.to_csv(METRICS_PATH, index=False)
    
    final_dff = pd.read_csv(
        os.path.join(
            settings.BASE_DIR,
            "media",
            "resnet_training_log.csv"
        )
    )
    return render(
        request,
        "users/training.html",
        {
            "results_df": final_dff.to_html(
                classes="table table-bordered table-striped",
                index=False
            )
        }
    )
from tensorflow.keras.models import load_model
from django.core.files.storage import FileSystemStorage
import cv2
import json
import numpy as np
import os
# ================= PREDICTION =================
def prediction(request):
    

    from django.conf import settings

    MODEL_PATH = os.path.join(
        settings.BASE_DIR,
        "media",
        "resnet50_weapon_model.keras"
    )

    LABEL_JSON_PATH = os.path.join(
        settings.BASE_DIR,
        "media",
        "class_labels.json"
    )

    UPLOAD_DIR = os.path.join(
        settings.BASE_DIR,
        "media",
        "uploads"
    )

    os.makedirs(UPLOAD_DIR, exist_ok=True)

    result = None
    confidence = None
    image_url = None

    model = load_model(MODEL_PATH)

    with open(LABEL_JSON_PATH, "r") as f:
        label_data = json.load(f)

    id_to_class = {int(k): v for k, v in label_data["id_to_class"].items()}

    if request.method == "POST" and request.FILES.get("image"):
        uploaded_file = request.FILES["image"]

        # ================= SAVE IMAGE =================
        fs = FileSystemStorage(location=UPLOAD_DIR)
        filename = fs.save(uploaded_file.name, uploaded_file)
        file_path = fs.path(filename)
        image_url = fs.url(filename)   # ✅ THIS is the key fix

        # ================= READ IMAGE =================
        img = cv2.imread(file_path)
        img = cv2.resize(img, (224, 224))
        img = img / 255.0
        img = np.expand_dims(img, axis=0)

        # ================= PREDICT =================
        preds = model.predict(img)
        class_id = int(np.argmax(preds))
        confidence = float(np.max(preds)) * 100
        result = id_to_class[class_id]

    return render(
        request,
        "users/prediction.html",
        {
            "result": result,
            "confidence": f"{confidence:.2f}" if confidence else None,
            "image_url": image_url
        }
    )







from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings

import base64
import cv2
import json
import numpy as np
import os

from tensorflow.keras.models import load_model


LIVE_MODEL_PATH = os.path.join(
    settings.BASE_DIR,
    "media",
    "resnet50_weapon_model.keras"
)

LIVE_LABEL_PATH = os.path.join(
    settings.BASE_DIR,
    "media",
    "class_labels.json"
)

live_model = load_model(LIVE_MODEL_PATH)

with open(LIVE_LABEL_PATH, "r") as f:
    live_label_data = json.load(f)

live_id_to_class = {
    int(k): v
    for k, v in live_label_data["id_to_class"].items()
}


def liveDetection(request):
    if not request.session.get("id"):
        return render(request, "userLoginForm.html")

    return render(
        request,
        "users/liveDetection.html"
    )


@csrf_exempt
def livePredict(request):

    if request.method != "POST":
        return JsonResponse(
            {"error": "POST request required"},
            status=405
        )

    try:
        data = json.loads(request.body)

        image_data = data.get("image")

        if not image_data:
            return JsonResponse(
                {"error": "No image received"},
                status=400
            )

        # Remove:
        # data:image/jpeg;base64,...
        image_data = image_data.split(",")[1]

        decoded = base64.b64decode(image_data)

        np_arr = np.frombuffer(
            decoded,
            np.uint8
        )

        img = cv2.imdecode(
            np_arr,
            cv2.IMREAD_COLOR
        )

        if img is None:
            return JsonResponse(
                {"error": "Invalid image"},
                status=400
            )

        img = cv2.resize(
            img,
            (224, 224)
        )

        img = img.astype(
            "float32"
        ) / 255.0

        img = np.expand_dims(
            img,
            axis=0
        )

        predictions = live_model.predict(
            img,
            verbose=0
        )

        class_id = int(
            np.argmax(predictions)
        )

        confidence = float(
            np.max(predictions)
        ) * 100

        result = live_id_to_class.get(
            class_id,
            "Unknown"
        )

        return JsonResponse({
            "result": result,
            "confidence": round(
                confidence,
                2
            )
        })

    except Exception as e:
        return JsonResponse(
            {
                "error": str(e)
            },
            status=500
        )