import ollama
import re
import importlib.util
import unittest

prompt = "Write a Python function 'binary_search' that returns index or -1"


model_name = "qwen2.5:0.5b"  

generated = ollama.generate(model=model_name, prompt=prompt)
raw_code = generated['response']

match_tag = re.search(r"\[PYTHON\]\s*(.*?)\s*\[/PYTHON\]", raw_code, re.DOTALL | re.IGNORECASE)
match_md = re.search(r"```(?:python)?(.*?)```", raw_code, re.DOTALL | re.IGNORECASE)

if match_tag:
    clean_code = match_tag.group(1).strip()
elif match_md:
    clean_code = match_md.group(1).strip()
else:
    clean_code = raw_code.strip()

file_name = "generated.py"
with open(file_name, "w") as f:
    f.write(clean_code)

print(f"Created file: {file_name}")

spec = importlib.util.spec_from_file_location("generated", file_name)
ai_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ai_module)

class TestAI(unittest.TestCase):
    def test_generated(self):
        if hasattr(ai_module, "binary_search"):
            t = ai_module.binary_search
            self.assertEqual(t([1,2,3,4,5], 4), 3)
            self.assertEqual(t([1,2,3,4,5], 10), -1)
            print("Binary search tests passed!")

        if hasattr(ai_module, "factorial"):
            t = ai_module.factorial
            self.assertEqual(t(5), 120)
            self.assertEqual(t(0), 1)
            print("Factorial tests passed!")

        if hasattr(ai_module, "is_prime"):
            t = ai_module.is_prime
            self.assertEqual(t(10), "No")
            self.assertEqual(t(19), "Yes")
            print("Prime tests passed!")

suite = unittest.TestLoader().loadTestsFromTestCase(TestAI)
result = unittest.TextTestRunner(verbosity=2).run(suite)
print(result)
