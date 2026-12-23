from flask import Flask, jsonify
app=Flask(__name__)
@app.route("/")
def home():
  return jsonify({
    "message": "Welcome to CI/CD pipeline!",
    "project": "Flask CI/CD Pipeline",
    "status": "success"})
@app.route("/health")
def health():
  return jsonify({
    "status": "unhealthy"
  }),200
@app.route("/version")
def version():
  return jsonify({
    "version": "1.0.0"
  })
if __name__=="__main__":
  app.run(host="0.0.0.0", port=5000, debug=False)
