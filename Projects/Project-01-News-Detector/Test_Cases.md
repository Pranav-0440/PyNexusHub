### Test Cases for Fake News Detector

---

#### **Test Case 1: Real News Found in NewsAPI**
**Input:**  
"NASA launches a new space telescope"

**Expected Output:**  
✅ "True" (Verified by NewsAPI)

**Test Steps:**  
1. Enter the news article "NASA launches a new space telescope" in the input box.  
2. Click on the "Check News" button.  
3. If NewsAPI finds the article, the output should be "True" with a success message.  

---

#### **Test Case 2: Fake News Not Found in NewsAPI & ML Model Predicts Fake**
**Input:**  
"Aliens have landed on Earth and taken over New York City"

**Expected Output:**  
❌ "False" (Not found in NewsAPI & ML predicts Fake)

**Test Steps:**  
1. Enter the fake news article in the input box.  
2. Click on the "Check News" button.  
3. Since this news is not in NewsAPI and ML model predicts it as fake, the output should be "False".  

---

#### **Test Case 3: Real News Not Found in NewsAPI but ML Model Predicts Real**
**Input:**  
"Government announces new policy for electric vehicles"

**Expected Output:**  
✅ "True" (Not found in NewsAPI but ML predicts Real)

**Test Steps:**  
1. Enter the news article "Government announces new policy for electric vehicles".  
2. Click on "Check News".  
3. If NewsAPI doesn't find it but the ML model predicts it as real, the output should be "True".  

---

#### **Test Case 4: Empty Input**
**Input:**  
"" (No text entered)

**Expected Output:**  
⚠ "Please enter some news text."

**Test Steps:**  
1. Leave the text area empty.  
2. Click on "Check News".  
3. The system should prompt a warning message.  

---

#### **Test Case 5: Very Short or Random Input**
**Input:**  
"asdfghjkl"

**Expected Output:**  
❌ "False" (No meaningful news found & ML predicts Fake)

**Test Steps:**  
1. Enter "asdfghjkl" as the news article.  
2. Click on "Check News".  
3. If it's gibberish, NewsAPI won't find it, and ML should predict it as Fake.  

---

#### **Test Case 6: NewsAPI Request Fails or API Key is Invalid**
**Simulation:**  
Set `NEWS_API_KEY = "invalid-key"`

**Expected Output:**  
⚠ "Error connecting to NewsAPI. Using Machine Learning Model Instead."

**Test Steps:**  
1. Enter a valid news article.  
2. Modify the API key to an incorrect one.  
3. Click "Check News".  
4. The system should detect the API failure and use the ML model instead.  

---

#### **Test Case 7: Edge Case – NewsAPI Returns Unreliable Data**
**Simulation:**  
NewsAPI returns incorrect or partial data for an input

**Expected Output:**  
✅ The system should gracefully handle incorrect API responses and still function correctly.

**Test Steps:**  
1. Simulate a bad API response (e.g., `response["articles"]` is empty).  
2. Check if the system still predicts using the ML model.  

---

### **Additional Test Cases You Can Add:**  
- **Performance Test:** How fast does the system respond?  
- **Scalability Test:** Can it handle multiple simultaneous requests?  
- **Mobile Compatibility Test:** Does the UI work on mobile?  
