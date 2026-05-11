import requests
import json

def emotion_detector(text_to_analyze):
    api_url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    payload = { "raw_document": { "text": text_to_analyze } }
    
    response = requests.post(api_url, json=payload, headers=headers)
    
    if response.status_code == 200:
        data = json.loads(response.text)
        emotion_scores = data['emotionPredictions'][0]['emotion']
        
        # Calculate the dominant emotion
        top_emotion = max(emotion_scores, key=emotion_scores.get)
        emotion_scores['dominant_emotion'] = top_emotion
        
        return emotion_scores
        
    elif response.status_code == 400:
        return {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion': None
        }

    return {}