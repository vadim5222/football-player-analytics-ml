import { Link, Outlet } from "@tanstack/react-router";
import { TanStackRouterDevtools } from '@tanstack/react-router-devtools'



const Layout = () => {
    return(
        <>
        <header>
            <a href="/" className="logo">Лого сайта</a>
            <nav>
                <ul>
                    <Link to='/'>Ссылка 1</Link>
                    <Link to='/'>Ссылка 2</Link>
                    <Link to='/'>Ссылка 3</Link>
                    <Link to='/'>Ссылка 4</Link>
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