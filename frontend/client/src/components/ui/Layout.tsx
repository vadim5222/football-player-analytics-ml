import { Link, Outlet } from "@tanstack/react-router";
import { TanStackRouterDevtools } from '@tanstack/react-router-devtools'



const Layout = () => {
    return(
        <>
        <header>
            <a href="/" className="logo">Лого сайта</a>
            <nav>
                <ul>
                    <Link to='/auth/register'>Регистрация</Link>
                    <Link to='/auth/login'>Вход</Link>
                </ul>
            </nav>
        </header>
        <main>
            <Outlet/>
            <TanStackRouterDevtools/>
        </main>
        <footer>
            <p>подвал сайта</p>
        </footer>
        </>
    )
}

export default Layout