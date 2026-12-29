import { createFileRoute } from "@tanstack/react-router";
import AuthLayout from "../../components/ui/AuthLayout";

export const Route = createFileRoute('/auth/')({
    component: AuthLayout
})