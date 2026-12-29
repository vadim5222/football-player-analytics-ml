import { Outlet } from "@tanstack/react-router"

const AuthLayout = () => {
    return(
        <>
        <p>обертка для регистрации и входа</p>
        <Outlet/>
        </>
    )
}

export default AuthLayout