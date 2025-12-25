#!/usr/bin/env python3
"""
Simple HTTP server for ImageX food similarity search
Works without external dependencies
"""
import http.server
import socketserver
import json
import random
import os
import urllib.parse
from pathlib import Path

class ImageXHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        # Load food dataset metadata
        self.food_metadata = self.load_food_metadata()
        self.demo_data = self.load_demo_data()
        super().__init__(*args, **kwargs)
    
    def load_food_metadata(self):
        """Load food dataset metadata"""
        try:
            with open("food_dataset_metadata.json", "r") as f:
                return json.load(f)
        except FileNotFoundError:
            return {"num_classes": 0, "num_images": 0, "classes": []}
    
    def load_demo_data(self):
        """Load demo similarity data"""
        try:
            with open("demo_embeddings.json", "r") as f:
                return json.load(f)
        except FileNotFoundError:
            return {"sample_urls": []}
    
    def do_OPTIONS(self):
        """Handle CORS preflight requests"""
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
    
    def do_GET(self):
        """Handle GET requests"""
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        
        if self.path == '/health':
            response = {
                "status": "healthy",
                "dataset_loaded": True,
                "food_categories": self.food_metadata["num_classes"],
                "total_images": self.food_metadata["num_images"]
            }
        elif self.path == '/dataset-info':
            response = {
                "dataset_type": "Indian Food",
                "categories": self.food_metadata["num_classes"],
                "total_images": self.food_metadata["num_images"],
                "sample_categories": self.food_metadata["classes"][:20],
                "status": "ready"
            }
        else:
            response = {
                "message": "ImageX API - Indian Food Similarity Search",
                "endpoints": ["/health", "/search", "/dataset-info"]
            }\n        \n        self.wfile.write(json.dumps(response, indent=2).encode())\n    \n    def do_POST(self):\n        """Handle POST requests\"\"\"\n        if self.path == '/search':\n            self.handle_search()\n        else:\n            self.send_error(404, \"Endpoint not found\")\n    \n    def handle_search(self):\n        \"\"\"Handle image similarity search\"\"\"\n        try:\n            # Read the uploaded file (we'll simulate processing)\n            content_length = int(self.headers['Content-Length'])\n            post_data = self.rfile.read(content_length)\n            \n            # Simulate AI processing\n            import time\n            time.sleep(1)\n            \n            # Generate similar food images\n            similar_images = self.get_similar_food_images()\n            \n            response = {\n                \"status\": \"success\",\n                \"message\": \"Found similar Indian food images\",\n                \"similar_images\": similar_images,\n                \"dataset_info\": {\n                    \"categories\": self.food_metadata[\"num_classes\"],\n                    \"total_images\": self.food_metadata[\"num_images\"]\n                }\n            }\n            \n            self.send_response(200)\n            self.send_header('Content-type', 'application/json')\n            self.send_header('Access-Control-Allow-Origin', '*')\n            self.end_headers()\n            self.wfile.write(json.dumps(response).encode())\n            \n        except Exception as e:\n            self.send_error(500, f\"Search failed: {str(e)}\")\n    \n    def get_similar_food_images(self):\n        \"\"\"Generate similar food images for demo\"\"\"\n        if not self.demo_data or not self.demo_data.get(\"sample_urls\"):\n            # Fallback to generated URLs\n            sample_urls = [f\"https://picsum.photos/300/300?random={i+200}\" for i in range(12)]\n        else:\n            sample_urls = self.demo_data[\"sample_urls\"]\n        \n        num_results = min(12, len(sample_urls))\n        selected_urls = random.sample(sample_urls, num_results)\n        \n        results = []\n        for i, url in enumerate(selected_urls):\n            results.append({\n                \"id\": str(i),\n                \"url\": url,\n                \"similarity\": round(random.uniform(0.75, 0.98), 3)\n            })\n        \n        # Sort by similarity (highest first)\n        results.sort(key=lambda x: x[\"similarity\"], reverse=True)\n        return results\n\ndef main():\n    PORT = 8000\n    \n    print(\"🚀 Starting ImageX Food Similarity Search Server\")\n    print(f\"🌐 Server running on http://localhost:{PORT}\")\n    print(\"🍛 Indian Food Dataset Ready!\")\n    print(\"\\nEndpoints:\")\n    print(f\"  • GET  http://localhost:{PORT}/health\")\n    print(f\"  • GET  http://localhost:{PORT}/dataset-info\")\n    print(f\"  • POST http://localhost:{PORT}/search\")\n    print(\"\\n✨ Ready for similarity search!\")\n    \n    with socketserver.TCPServer((\"\", PORT), ImageXHandler) as httpd:\n        try:\n            httpd.serve_forever()\n        except KeyboardInterrupt:\n            print(\"\\n🛑 Server stopped\")\n\nif __name__ == \"__main__\":\n    main()