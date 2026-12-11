from app import create_app

from dotenv import load_dotenv

# .envファイルを明示的に読み込む
load_dotenv()


app = create_app()

if __name__ == '__main__':
    app.debug = True
    app.run()