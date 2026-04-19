»
import json

try:
    content = open('benchmark_results.txt', encoding='utf-16').read()
    start = content.find('BENCHMARK_RESULTS_START')
    end = content.find('BENCHMARK_RESULTS_END')
    if start != -1 and end != -1:
        json_str = content[start+24:end]
        data = json.loads(json_str)
        
        print("| Model | Accuracy | Precision | Recall | F1 Score |")
        print("| :--- | :--- | :--- | :--- | :--- |")
        for d in data:
            print(f"| {d['Model']} | {d['Accuracy']:.4f} | {d['Precision']:.4f} | {d['Recall']:.4f} | {d['F1 Score']:.4f} |")
    else:
        print("JSON markers not found")
except Exception as e:
    print(f"Error: {e}")
»*cascade082\file:///c:/Users/Rathindra/Desktop/Minor%20Project/cardiopulmonary_ai/src/print_benchmark.py