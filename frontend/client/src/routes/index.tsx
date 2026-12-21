import { createFileRoute } from "@tanstack/react-router";


export const Route = createFileRoute('/')({
    component: Home
})

function Home() {
    return(
        <>
        <h1>Главная страница</h1>
        </>
    )
}