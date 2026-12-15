#include <cpr/cpr.h>
#include <iostream>
#include <Eigen/Dense>
#include <nlohmann/json.hpp>
#include <chrono>
#include <cassert>

using json = nlohmann::json;

class Task{
    public:
        int size;
        int identifier;
        double time;
        Eigen::MatrixXd a;
        Eigen::VectorXd b;
        Eigen::VectorXd x;
        

    Task (int size, int identifier=0) : time(0.0), identifier(identifier), size(size) {
        a = Eigen::MatrixXd::Random(size, size);
        b = Eigen::VectorXd::Random(size);
        x = Eigen::VectorXd::Zero(size);
    }


    Task(const std::string& text) {
        json data = json::parse(text);

        identifier = data["identifier"].get<int>();
        size = data["size"].get<int>();
        time = data["time"].get<double>();

        a.resize(size, size);
        b.resize(size);
        x.resize(size);

        for (int i = 0; i < size; i++) {
            for (int j = 0; j < size; j++) {
                a(i, j) = data["a"][i][j].get<double>();
            }
        }

        for (int i = 0; i < size; i++) {
            b(i) = data["b"][i].get<double>();
            x(i) = data["x"][i].get<double>();
        }
    }

    void work() {
        auto start = std::chrono::steady_clock::now();

        x = a.partialPivLu().solve(b);

        auto end = std::chrono::steady_clock::now();

        time = std::chrono::duration<double>(end - start).count();
    }


    std::string to_json() const {
        json data;

        json json_a = json::array();

        for (int i = 0; i < a.rows(); i++) {
            json row = json::array();

            for (int j = 0; j < a.cols(); j++) {
                row.push_back(a(i, j));
            }

            json_a.push_back(row);
        }

        json json_b = json::array();
        json json_x = json::array();

        for (int i = 0; i < size; i++) {
            json_b.push_back(b(i));
            json_x.push_back(x(i));
        }


        data["identifier"] = identifier;
        data["size"] = size;
        data["time"] = time;
        data["a"] = json_a;
        data["b"] = json_b;
        data["x"] = json_x;

        return data.dump();
    }

    bool operator==(const Task& other) const {
        return identifier == other.identifier
            && size == other.size
            && time == other.time
            && a == other.a
            && b == other.b
            && x == other.x;
    }
}

def main() {
    Task t1(200);
    Task t2(t1.to_json());

    assert(t1 == t2);
}
