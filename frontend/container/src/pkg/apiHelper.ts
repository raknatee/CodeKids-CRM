type METHOD = "GET" | "POST" 

const callAPI = async (path: string, method: METHOD, payload: any, onSuccess: (data: any)=>void = ()=>{}, onFail: ()=>void = ()=>{}) =>{
    const resp = await fetch(path, {
        "method": method,
        "body": JSON.stringify(payload),
        "headers": { "Content-Type": "application/json" },
    })
    if(resp.status === 200){
        const jsonData = await resp.json()
        onSuccess(jsonData)
        return
    }

    onFail()
    return

}

export {callAPI}