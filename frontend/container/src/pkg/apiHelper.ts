type METHOD = "GET" | "POST"

const callAPI = async (path: string, method: METHOD, payload: any, onSuccess: (data: any) => void = () => { }, onFail: () => void = () => { }) => {
    let resp: Response;
    if (payload) {
        resp = await fetch(path, {
            "method": method,
            "body": JSON.stringify(payload),
            "headers": { "Content-Type": "application/json" },
        })
    } else {
        resp = await fetch(path, {
            "method": method,
            "headers": { "Content-Type": "application/json" },
        })
    }

    if (resp.status === 200) {
        const jsonData = await resp.json()
        onSuccess(jsonData)
        return
    }

    onFail()
    return

}

export { callAPI }