import requests

WEBHOOK_URL = "https://discord.com/api/webhooks/1524383227018608850/zXnnGCtpDSKA7EM3fqpKvb-gpHXtolY2cO5jqOJqr2xiM2ZZ27HZ1QedkTmAoKS7E917"

def send_discord_message(content: str):
    data = {"content": content}
    response = requests.post(WEBHOOK_URL, json=data)

    if response.status_code in (200, 204):
        print("Discordへの送信に成功しました。")
    else:
        print(f"送信に失敗しました。ステータスコード: {response.status_code}")

if __name__ == "__main__":
    send_discord_message("通知テスト：ツールから送信しています！")
