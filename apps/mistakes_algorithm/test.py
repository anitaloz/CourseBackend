import re


def apply_transformation(code, pattern, replacement, description):
    modified_code = re.sub(pattern, replacement, code, count=1)
    print(f"\n--- {description} ---")
    print("Исходный код:\n", code)
    print("После преобразования:\n", modified_code)
    return modified_code


sample_code = """
int main() {
    int i = 0;
    int n = 10;

    while (i < n) {
        i++;
    }

    if (i == n) {
        printf("Done");
    }

    for (int j = 0; j < n; j++) {
        printf("%d", j);
    }
}
"""

print("=== Демонстрация генерации ошибок ===")

# 1. Ложный пустой цикл
pattern_while = r'while\s*\((.*?)\)'
replacement_while = r'while(\1);'
apply_transformation(sample_code, pattern_while, replacement_while,
                     "1. Ложный пустой цикл")

# 2. Ложный if
pattern_if = r'if\s*\((.*?)\)'
replacement_if = r'if(\1);'
apply_transformation(sample_code, pattern_if, replacement_if,
                     "2. Ложный if")

# 3. Ошибка границы цикла (< → <=)
pattern_boundary = r'(for\s*\([^;]+;[^<>=!]*?)<(?=[^;]*;)'
replacement_boundary = r'\1<='
apply_transformation(sample_code, pattern_boundary, replacement_boundary,
                     "3. Ошибка границы цикла")

pattern_boundary = r'(while\s*\([^<>=!]*?)<(?=[^)]*\))'
replacement_boundary = r'\1<='
apply_transformation(sample_code, pattern_boundary, replacement_boundary,"3. Ошибка границы цикла")

# 4. Ошибка с инкрементом (i++ → ++i)
pattern_increment = r'\bi\+\+'
replacement_increment = r'++i'
apply_transformation(sample_code, pattern_increment, replacement_increment,
                     "4. Ошибка с инкрементом")

# 5. Замена == на =
pattern_equals = r'=='
replacement_equals = r'='
apply_transformation(sample_code, pattern_equals, replacement_equals,
                     "5. Замена == на =")