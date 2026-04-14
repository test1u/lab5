#include <ctime>

int main() 
{
    crow::SimpleApp app;
    CROW_ROUTE(app, "/time")([](){
        crow::json::wvalue x;
        x["time"] = std::time(nullptr);
        return x;
    });
    app.port(3030).multithreaded().run();
}
