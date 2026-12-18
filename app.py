import json

def main(request):
    # 处理飞书验证请求
    if request.method == 'POST':
        data = request.get_json()
        if data.get('type') == 'url_verification':
            return {
                'statusCode': 200,
                'headers': {'Content-Type': 'application/json'},
                'body': json.dumps({'challenge': data.get('challenge', '')})
            }
        
        # 处理正常消息
        return {
            'statusCode': 200,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({'code': 0, 'msg': 'success'})
        }
    
    return {'statusCode': 200, 'body': 'OK'}
