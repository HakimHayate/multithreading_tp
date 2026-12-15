

class Minion {
public:

    void execute() {
        while (true) {
            cpr::Response response = cpr::Get(
                cpr::Url{"http://localhost:8000"}
            );

            Task task(response.text);

            task.work();

            cpr::Response result = cpr::Post(
                cpr::Url{"http://localhost:8000"},
                cpr::Body{task.to_json()},
                cpr::Header{{"Content-Type", "application/json"}}
            );
        }
    }
}

int main() {
    Minion minion;
    minion.execute();

    return 0;
}