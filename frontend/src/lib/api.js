// 데이터 송수신을 위한 라이브러리 (백엔드서버와의 데이터 송수신을 담당하는 api)
const fastapi = (operation,url,params,success_callback,failure_callback)=>{
    let method = operation // get post put delete
    let content_type = 'application/json' 
    let body = JSON.stringify(params)
    let _url = import.meta.env.VITE_SERVER_URL/*'http://127.0.0.1:8000'*/+url // /api/question/list 요청url
    //params {page:1,keyword:"마크다운"} 요청데이터
    if(method==='get'){
        _url +="?"+ new URLSearchParams(params) //쿼리스트링 사용하려고 하나부다
    }
    let options = {
        method:method,
        headers:{
            "Content-Type":content_type
        }
    }
    if(method !=='get'){
        options['body'] = body
    }
    fetch(_url,options).then(response=>{
        // 답변 작성시에는 출력이 없음
        if(response.status===204){ // no content
            if(success_callback){
                success_callback()
            }
            return
        }
        // 리스트, 상세보기
        response.json().then(json=>{
            if(response.status >=200 && response.status<300){ // 200~299
                if(success_callback){
                    success_callback(json)
                }
            }else{
                if(failure_callback){
                    failure_callback(json)
                }else{
                    alert(JSON.stringify(json))
                }
            }
        })
        .catch(error=>{
            alert(JSON.stringify(error))
        })
    })
}

export default fastapi