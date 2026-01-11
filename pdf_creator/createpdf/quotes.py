import random

def message():
    quotes = [
        'print("Code sharing made easy")',
        'console.log("Code sharing made easy");',
        'System.out.println("Code sharing made easy");',
        'printf("Code sharing made easy");',
        'std::cout << "Code sharing made easy";',
        'Console.WriteLine("Code sharing made easy");',
        'echo "Code sharing made easy";',
        'puts "Code sharing made easy"',
        'fmt.Println("Code sharing made easy")',
        'println!("Code sharing made easy");',
        'print("Code sharing made easy")',
        'println("Code sharing made easy")',
        'console.log("Code sharing made easy");',
        'echo "Code sharing made easy"',
        "SELECT 'Code sharing made easy';",
        '<p>Code sharing made easy</p>',
        '.banner::after { content: "Code sharing made easy"; }',
        '{ "message": "Code sharing made easy" }',
        'message: Code sharing made easy',
        '; Code sharing made easy'
    ]
    return random.choice(quotes)
    
