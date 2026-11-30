from flask import Flask, render_template, request, jsonify
app = Flask(__name__)
def get_farming_answer(question, language="en"):

    question = question.lower()
    answers = {
        "yellow": {
            "en": "Yellow leaves may be caused by overwatering, nutrient deficiency or pests. Check soil moisture and inspect your plants.",
            "mr": "पाने पिवळी होण्याची कारणे जास्त पाणी, पोषक तत्वांची कमतरता किंवा कीड असू शकतात. मातीतील ओलावा तपासा.",
            "hi": "पत्ते पीले होने का कारण अधिक पानी, पोषक तत्वों की कमी या कीट हो सकते हैं। मिट्टी की नमी जांचें।"
        },
        "tomato": {
            "en": "For healthy tomato plants, provide sufficient sunlight, water regularly and check for pests and diseases.",
            "mr": "टोमॅटोच्या चांगल्या वाढीसाठी पुरेसा सूर्यप्रकाश द्या, नियमित पाणी द्या आणि किडींची तपासणी करा.",
            "hi": "टमाटर के अच्छे विकास के लिए पर्याप्त धूप दें, नियमित पानी दें और कीटों की जांच करें।"
        },
        "water": {
            "en": "Water crops according to soil moisture, crop type and weather. Avoid excessive watering.",
            "mr": "मातीतील ओलावा, पिकाचा प्रकार आणि हवामानानुसार पाणी द्या. जास्त पाणी देणे टाळा.",
            "hi": "मिट्टी की नमी, फसल के प्रकार और मौसम के अनुसार पानी दें। अधिक पानी देने से बचें।"
        },
        "pest": {
            "en": "Inspect plants regularly for pests. Identify the pest before choosing any treatment. Consult a local agriculture expert.",
            "mr": "पिकांची नियमितपणे किडींसाठी तपासणी करा. उपाय निवडण्यापूर्वी किडीची ओळख करा आणि कृषी तज्ज्ञांचा सल्ला घ्या.",
            "hi": "फसलों की नियमित रूप से कीटों के लिए जांच करें। उपचार चुनने से पहले कीट की पहचान करें और कृषि विशेषज्ञ से सलाह लें।"
        },
        "fertilizer": {
            "en": "Choose fertilizer according to soil testing and crop requirements. Avoid excess fertilizer.",
            "mr": "माती परीक्षण आणि पिकांच्या गरजेनुसार खत निवडा. जास्त खत वापरणे टाळा.",
            "hi": "मिट्टी की जांच और फसल की जरूरत के अनुसार खाद चुनें। अधिक खाद का उपयोग न करें।"
        },
        "rice": {
            "en": "For rice cultivation, select a suitable variety for your region and follow recommended irrigation and nutrient practices.",
            "mr": "भात लागवडीसाठी आपल्या भागाला योग्य वाण निवडा आणि शिफारस केलेल्या सिंचन व खत व्यवस्थापनाचे पालन करा.",
            "hi": "धान की खेती के लिए अपने क्षेत्र के अनुकूल किस्म चुनें और उचित सिंचाई तथा पोषक तत्व प्रबंधन अपनाएं।"
        },
        "wheat": {
            "en": "For wheat cultivation, use a suitable variety and follow recommended sowing, irrigation and nutrient practices.",
            "mr": "गहू लागवडीसाठी योग्य वाण निवडा आणि शिफारस केलेल्या पेरणी, सिंचन व खत व्यवस्थापनाचे पालन करा.",
            "hi": "गेहूं की खेती के लिए उपयुक्त किस्म चुनें और सही बुवाई, सिंचाई तथा पोषक तत्व प्रबंधन अपनाएं।"
        }
    }

    # Match question with keywords
    if "yellow" in question or "leaves" in question or "पिवळी" in question or "पीले" in question:
        key = "yellow"

    elif "tomato" in question or "टोमॅटो" in question or "टमाटर" in question:
        key = "tomato"

    elif "water" in question or "watering" in question or "पाणी" in question or "पानी" in question:
        key = "water"

    elif "pest" in question or "insect" in question or "कीड" in question or "कीट" in question:
        key = "pest"

    elif "fertilizer" in question or "fertiliser" in question or "खत" in question or "उर्वरक" in question:
        key = "fertilizer"

    elif "rice" in question or "धान" in question or "भात" in question:
        key = "rice"

    elif "wheat" in question or "गहू" in question or "गेहूं" in question:
        key = "wheat"

    else:
        if language == "mr":
            return "कृपया तुमच्या पिकाबद्दल किंवा शेतीच्या समस्येबद्दल अधिक माहिती द्या."
        elif language == "hi":
            return "कृपया अपनी फसल या खेती की समस्या के बारे में अधिक जानकारी दें।"
        return "Please provide more details about your crop or farming problem."

    return answers[key].get(language, answers[key]["en"])


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():

    try:
        data = request.get_json(silent=True) or {}

        question = data.get("question", "").strip()
        language = data.get("language", "en")

        if not question:
            return jsonify({"answer": "Please enter your question."})

        if language not in ["en", "mr", "hi"]:
            language = "en"

        answer = get_farming_answer(question, language)

        print("Question received:", question)
        print("Selected language:", language)
        print("Answer generated:", answer)

        return jsonify({"answer": answer})

    except Exception as error:
        print("Error:", error)
        return jsonify({"answer": "Something went wrong. Please try again."}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)