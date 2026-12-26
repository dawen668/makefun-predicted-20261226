import os
import shutil


def main():
    os.makedirs('/output', exist_ok=True)
    src = '/bot/PREDICTED.json' if os.path.exists('/bot/PREDICTED.json') else 'PREDICTED.json'
    shutil.copyfile(src, '/output/PREDICTED.json')


if __name__ == '__main__':
    main()
